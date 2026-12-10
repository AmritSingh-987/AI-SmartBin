# AI-SmartBin
AI SmartBin — MobileCLIP-S0 + Gemini API
Savonia University of Applied Sciences | Final Project | 2026
Intelligent waste recognition and sorting guidance system using Raspberry Pi 5, dual cameras, MobileCLIP-S0, Gemini API and Python.

AI SmartBin is a Raspberry Pi-based waste recognition and sorting guidance prototype. It combines dual-camera computer vision, local image-text recognition and conditional cloud-based verification to help users identify waste and select an appropriate disposal category in Finland.
Features
Raspberry Pi 5 with two IMX219 cameras capturing different views of one item.
Local zero-shot recognition using Apple's pretrained MobileCLIP-S0.
Extensible waste descriptions without retraining the entire model.
Gemini API integration for additional image analysis when needed.
Persistent AI worker, Linux systemd services and Unix socket communication.
Object identification, material information and waste-sorting guidance.
Interactive scanning controls and display feedback.
Separate handling of unidentified items and mixed waste.
Hardware and software
Hardware	Software
Raspberry Pi 5	Raspberry Pi OS / Linux
Two IMX219 cameras	Python, PyTorch, MobileCLIP
Display and scanning controls	Gemini API
Custom enclosure and 3D-printed supports	Bash, systemd, Unix sockets
Software architecture
```mermaid
flowchart TD
    A[User starts scan] --> B[Interactive interface / hardware controls]
    B --> C[smartbin-scan / scan.sock]
    C --> D[Camera application]
    D --> E[Persistent AI worker]
    E --> F[HybridRecognizer]
    F --> G[MobileCLIP-S0]
    H[Waste descriptions] --> G
    G --> I{Additional verification needed?}
    I -->|Yes| J[Gemini API]
    I -->|No| K[Local recognition result]
    J --> L[Final recognition decision]
    K --> L
    L --> M[Waste classification and display]
```
The main application is launched by `smartbin.service` through `start_smartbin.sh`. The diagram represents logical request flow, not a strict sequence of service startup.
Main source files
File or component	Responsibility
`bin/smartbin-interactive-v2`	Interactive scanning interface
`smartbin-hardware.service`	Hardware background service
`hardware/smartbin_hardware_v2.py`	Hardware controls and display interaction
`/usr/local/bin/smartbin-scan`	Sends scanning requests
`scan.sock`	Local inter-process communication
`smartbin.service`	Main application service
`start_smartbin.sh`	Application startup script
`live_camera_preview_v4.py`	Dual-camera application
`persistent_ai_worker.py`	Persistent recognition worker
`hybrid_identify_v2.py`	HybridRecognizer and local/cloud recognition logic
`smartbin_finnish.py`	Waste descriptions, categories and materials
`ml-mobileclip/checkpoints/mobileclip_s0.pt`	Pretrained model checkpoint
Running the existing prototype
These commands assume the project, Python environment, camera configuration and services are already installed on the Raspberry Pi. A clean-install procedure has not been verified.
```bash
cd ~/smartbin
./bin/smartbin-interactive-v2
```
Place one waste item in the scanning area and press ENTER to scan.
Check cameras and services
```bash
rpicam-hello --list-cameras
systemctl status smartbin.service
systemctl status smartbin-hardware.service
```
Inspect service configuration and logs
```bash
systemctl cat smartbin.service
systemctl cat smartbin-hardware.service
journalctl -u smartbin.service -n 50 --no-pager
journalctl -u smartbin.service -f
```
Press Ctrl+C to exit live log monitoring.
Inspect source files
```bash
cd ~/smartbin
less bin/smartbin-interactive-v2
less hardware/smartbin_hardware_v2.py
less /usr/local/bin/smartbin-scan
less "$(find ~/smartbin -name 'start_smartbin.sh' -type f -print -quit)"
less "$(find ~/smartbin -name 'live_camera_preview_v4.py' -type f -print -quit)"
less "$(find ~/smartbin -name 'persistent_ai_worker.py' -type f -print -quit)"
less "$(find ~/smartbin -name 'hybrid_identify_v2.py' -type f -print -quit)"
less "$(find ~/smartbin -name 'smartbin_finnish.py' -type f -print -quit)"
```
Press `q` after viewing each file. If a file is missing, locate it before proceeding.
How MobileCLIP-S0 works
MobileCLIP-S0 uses an image encoder and a text encoder to represent images and descriptions in a shared embedding space. Our application compares both camera views with predefined waste descriptions and combines their matching scores. The highest-scoring candidate provides the initial recognition result.
Illustrative Python implementation
The following example demonstrates the core MobileCLIP integration using its public API. It is not a verbatim copy of the deployed SmartBin source files. Run it from the project root with the required packages and model checkpoint available, and replace the example image paths with actual captures.
```python
import torch
import mobileclip
from PIL import Image

model, _, preprocess = mobileclip.create_model_and_transforms(
    'mobileclip_s0',
    pretrained='ml-mobileclip/checkpoints/mobileclip_s0.pt'
)
model.eval()
tokenizer = mobileclip.get_tokenizer('mobileclip_s0')

# Example candidates only; the application uses its own waste descriptions.
labels = ['plastic packaging', 'metal can', 'glass jar', 'cardboard box']
images = torch.stack([
    preprocess(Image.open(path).convert('RGB'))
    for path in ['camera1.jpg', 'camera2.jpg']
])

with torch.inference_mode():
    text_features = model.encode_text(tokenizer(labels))
    image_features = model.encode_image(images)
    text_features = torch.nn.functional.normalize(text_features, dim=-1)
    image_features = torch.nn.functional.normalize(image_features, dim=-1)
    scores = image_features @ text_features.T
    combined_scores = scores.mean(dim=0)
    best_index = combined_scores.argmax().item()

print(labels[best_index], combined_scores[best_index].item())
```
Similarity scores are not calibrated probabilities or measured system accuracy.
Gemini API integration
The hybrid recognition layer can request additional image analysis through Gemini when verification is needed. The final identification is then passed to the waste classification logic. Local inference does not require internet access once the model and dependencies are installed; Gemini requests require connectivity and valid API credentials.
```bash
# Locate recognition-related code (privately credentials API here.
grep -nEi 'mobileclip|encode_image|encode_text|argmax|threshold|gemini' \
  "$(find ~/smartbin -name 'hybrid_identify_v2.py' -type f -print -quit)"
```
The exact deployed API model, request format, activation threshold and error handling must be checked in the actual source code. Never publish API keys, environment files containing secrets, or private logs. Configure credentials according to the deployed application's settings.
Waste classification
Recognition and disposal guidance are separate responsibilities. An object prediction alone does not establish its material or correct disposal route. The application considers plastic packaging, metal, cardboard, glass, biowaste and mixed waste, with an additional unsorted category for unidentified objects. Deposit-return packaging, hazardous waste and other special items may require separate guidance. The prototype provides guidance rather than mechanical sorting.
Testing and limitations
The team tested hardware, camera capture, recognition and the integrated scanning workflow. Visually similar materials, lighting, occlusion and incomplete labels can affect recognition. Gemini verification does not guarantee correctness. No verified overall accuracy figure is available for the final prototype. The system handles one physical waste item per scan.


---

## Project Team

**Savonia University of Applied Sciences — Final Project 2026**

- Amrit Singh
- Parvez Alam
- Talal Khan
- Md Anwar Hossen
- Chigozirim Oguedoihu

---

## Technical References

- [Apple MobileCLIP — Source Code and Model Documentation](https://github.com/apple/ml-mobileclip)
- [Google Gemini API — Official Documentation](https://ai.google.dev/gemini-api/docs)
- [Raspberry Pi — Camera Software Documentation](https://www.raspberrypi.com/documentation/computers/camera_software.html)
- [Finnish Waste Sorting Guidance — Kierratys.info](https://www.kierratys.info/)

---

## Repository Publication Note

This repository documents the final architecture, technical implementation, operational commands and an illustrative recognition example of the AI SmartBin project.

The original deployed source files, service configurations and dependency versions should be exported from the Raspberry Pi and reviewed before publication.

API keys, private credentials and sensitive configuration files must not be included in the public repository.

No license is currently assumed for team-authored source code. Applicable third-party licenses and copyright notices must be retained.

---

