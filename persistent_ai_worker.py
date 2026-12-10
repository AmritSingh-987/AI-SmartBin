from hybrid_identify_v2 import HybridRecognizer
import json
import sys

def main():
    recognizer = HybridRecognizer()
    for line in sys.stdin:
        try:
            request = json.loads(line)
            result = recognizer.identify(request["images"])
        except Exception:
            result = {"object":"unknown","material":"unknown","category":"unsorted","source":"error"}
        print(json.dumps(result), flush=True)

if __name__ == "__main__":
    main()
