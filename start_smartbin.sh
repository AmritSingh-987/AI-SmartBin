#!/bin/bash
set -e
cd /home/pi/smartbin
export GST_PLUGIN_PATH_1_0="/usr/local/lib/aarch64-linux-gnu/gstreamer-1.0"
export LD_LIBRARY_PATH="/usr/local/lib/aarch64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export GST_REGISTRY_1_0="/home/pi/.cache/smartbin/gst-registry.bin"
mkdir -p /home/pi/.cache/smartbin
if [[ -r /home/pi/.config/smartbin/gemini.env ]]; then
    source /home/pi/.config/smartbin/gemini.env
fi
echo "Starting AI SMARTBIN..."
exec /usr/bin/python3 -u /home/pi/smartbin/live_camera_preview_v4.py
