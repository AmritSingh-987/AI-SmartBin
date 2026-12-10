"""Reconstructed RGB1602 LCD and SELECT button interface."""
import importlib
import json
import os
import socket
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def request(command):
    with socket.socket(socket.AF_UNIX) as client:
        client.settimeout(110)
        client.connect(str(ROOT/'scan.sock'))
        client.sendall((command+'\n').encode())
        with client.makefile('r') as response:
            return json.loads(response.readline())

def main():
    from gpiozero import Button
    from gpiozero.pins.lgpio import LGPIOFactory
    pin = os.environ.get('SMARTBIN_SELECT_GPIO')
    if pin is None:
        raise RuntimeError('Configure verified SELECT BCM GPIO first')
    sys.path.insert(0,str(ROOT/'hardware/DFRobot_RGB1602_RaspberryPi'))
    # Driver module and constructor must match the installed vendor library.
    module = importlib.import_module(os.getenv('SMARTBIN_LCD_MODULE','DFRobot_RGB1602'))
    driver = getattr(module,os.getenv('SMARTBIN_LCD_CLASS','DFRobot_RGB1602'))
    lcd = driver(16,2)
    factory = LGPIOFactory()
    button = Button(int(pin),pull_up=True,bounce_time=0.1,pin_factory=factory)
    pending = threading.Event()
    button.when_pressed = pending.set
    last = None
    def display(first,second,color):
        nonlocal last
        frame = (first[:16],second[:16],color)
        if frame == last:
            return
        lcd.setRGB(*color)
        for row,line in enumerate(frame[:2]):
            lcd.setCursor(0,row)
            lcd.printout(line.ljust(16))
        last = frame
    try:
        while True:
            if pending.is_set():
                pending.clear()
                display('AI SMARTBIN','Scanning...', (0,0,255))
                try:
                    result = request('SCAN')
                except (OSError,ValueError):
                    result = {'state':'ERROR'}
            else:
                try:
                    result = request('STATUS')
                except (OSError,ValueError):
                    result = {'state':'ERROR'}
            state = result.get('state','READY')
            if state in ('SCANNING','BUSY'):
                display('AI SMARTBIN','Scanning...', (0,0,255))
            elif state == 'RESULT':
                display(str(result.get('object','Item')),str(result.get('category','Check sorting')),(0,255,0))
            elif state in ('UNKNOWN','ERROR'):
                display('Check item','Unsorted',(255,120,0))
            else:
                display('AI SMARTBIN','Press SELECT',(0,0,255))
            time.sleep(0.5)
    finally:
        button.close()
        factory.close()
        display('AI SMARTBIN','Hardware stopped',(0,0,255))

if __name__ == '__main__':
    main()
