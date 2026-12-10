





# AI-SmartBin

### AI SmartBin — MobileCLIP-S0 + Gemini API

**Savonia University of Applied Sciences | IoT Project 1| 2026**

Intelligent waste recognition and sorting guidance system using Raspberry Pi 5, dual cameras, MobileCLIP-S0, Gemini API and Python.

---

## 🎥 Project Demonstration

Watch our AI SmartBin prototype in action, demonstrating
object recognition and intelligent waste classification.

[▶ Watch the Demonstration Video](./VIDEO%20DEMONSTRATION.mp4)



## Project Overview

AI SmartBin is a Raspberry Pi-based waste recognition and sorting guidance prototype. It combines dual-camera computer vision, local image-text recognition and conditional cloud-based verification to help users identify waste and select an appropriate disposal category in Finland.

The system identifies individual waste items, recognises their materials when possible and provides sorting guidance through an integrated LCD display.

## Final Prototype


<p align="center">
  <img src="./final-prototype.jpeg" alt="AI SmartBin final working prototype" width="850">
</p>


<p align="center">
  <em>Final AI SmartBin prototype demonstrating object recognition and material identification using a dual-camera system.</em>
</p>

---

## Features

- Raspberry Pi 5 with two IMX219 cameras capturing different views of one item.
- Local zero-shot recognition using Apple's pretrained MobileCLIP-S0.
- Extensible waste descriptions without retraining the entire model.
- Gemini API integration for additional image analysis when needed.
- Persistent AI worker, Linux systemd services and Unix socket communication.
- Object identification, material information and waste-sorting guidance.
- Interactive scanning controls and LCD display feedback.
- Separate handling of unidentified items and mixed waste.
- Waste-sorting guidance based on Finnish guidelines.
- Custom-designed and 3D-printed hardware structures.

---

## Hardware and Software

### Hardware Components

| Component | Description |
|---|---|
| Raspberry Pi 5 | Main processing unit |
| Processor | Quad-core Arm Cortex-A76 at 2.4 GHz |
| Cameras | 2 × IMX219, 8 MP each |
| Camera resolution | 3280 × 2464 pixels |
| Display | 16 × 2 character LCD |
| Controls | Five push buttons |
| Camera supports | Custom 3D-printed adjustable camera towers |
| Enclosure | Custom 3D-printed enclosure |
| Scanning platform | White surface for waste item placement |

### Software Technologies

| Technology | Purpose |
|---|---|
| Raspberry Pi OS / Linux | Operating system |
| Python | Main application development |
| PyTorch | Local model inference |
| MobileCLIP-S0 | Image-text recognition |
| Gemini API | Additional image analysis |
| Bash | Application startup and operational scripts |
| systemd | Background service management |
| Unix sockets | Inter-process communication |
| Raspberry Pi camera software | Camera capture and management |

### Hardware Setup


<p align="center">
  <img src="./hardware-setup.jpeg" alt="Raspberry Pi 5 and dual IMX219 camera setup" width="850">
</p>

<p align="center">
  <em>Raspberry Pi 5 enclosure, dual IMX219 cameras and custom 3D-printed camera mounting structures.</em>
</p>

---

## Software Architecture

The software architecture combines camera capture, persistent recognition processing, local image-text recognition, conditional cloud verification and waste classification.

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

The main application is launched by `smartbin.service` through `start_smartbin.sh`.

The diagram represents the logical request flow, not a strict sequence of service startup.

---

## System Workflow

1. The user places one waste item on the scanning platform.
2. The user initiates a scan through the interactive interface or hardware controls.
3. Two IMX219 cameras capture different views of the item.
4. Captured images are passed to the persistent recognition worker.
5. MobileCLIP-S0 compares the images with predefined waste descriptions.
6. Gemini API can provide additional image analysis when verification is needed.
7. The system determines the object and its material when possible.
8. The waste classification logic determines the appropriate disposal category.
9. The recognition result is presented on the display.
10. Unidentified items are handled separately instead of being automatically classified as mixed waste.

---

## Main Source Files

| File or Component | Responsibility |
|---|---|
| `bin/smartbin-interactive-v2` | Interactive scanning interface |
| `smartbin-hardware.service` | Hardware background service |
| `hardware/smartbin_hardware_v2.py` | Hardware controls and display interaction |
| `/usr/local/bin/smartbin-scan` | Sends scanning requests |
| `scan.sock` | Local inter-process communication |
| `smartbin.service` | Main application service |
| `start_smartbin.sh` | Application startup script |
| `live_camera_preview_v4.py` | Dual-camera application |
| `persistent_ai_worker.py` | Persistent recognition worker |
| `hybrid_identify_v2.py` | HybridRecognizer and local/cloud recognition logic |
| `smartbin_finnish.py` | Waste descriptions, categories and materials |
| `ml-mobileclip/checkpoints/mobileclip_s0.pt` | Pretrained model checkpoint |

### Planned Repository Structure

```bash
AI-SmartBin/
├── README.md
├── .gitignore
├── .env.example
├── requirements.txt
├── smartbin_finnish.py
├── hybrid_identify_v2.py
├── persistent_ai_worker.py
├── live_camera_preview_v4.py
├── start_smartbin.sh
├── hardware/
│   └── smartbin_hardware_v2.py
├── bin/
│   ├── smartbin-interactive-v2
│   └── smartbin-scan
├── services/
│   ├── smartbin.service
│   └── smartbin-hardware.service
└── docs/
    └── project_photos/
        ├── final-prototype.jpeg
        ├── hardware-setup.jpeg
        └── smartbin-flyer.png
```

The structure above represents the intended repository organisation. The original deployed source files and service configurations must be exported from the Raspberry Pi before publication.

---

## Running the Existing Prototype

These commands assume that the project, Python environment, camera configuration and system services are already installed on the Raspberry Pi.

A clean-install procedure has not yet been verified.

### Start the Interactive Scanning Interface

```bash
cd ~/smartbin
./bin/smartbin-interactive-v2
```

Place one waste item in the scanning area and press ENTER to scan.

---

## Check Cameras and Services

### Check Connected Cameras

```bash
rpicam-hello --list-cameras
```

### Check Main Application Service

```bash
systemctl status smartbin.service
```

### Check Hardware Service

```bash
systemctl status smartbin-hardware.service
```

---

## Inspect Service Configuration and Logs

### View Main Application Service

```bash
systemctl cat smartbin.service
```

### View Hardware Service

```bash
systemctl cat smartbin-hardware.service
```

### View Recent Application Logs

```bash
journalctl -u smartbin.service -n 50 --no-pager
```

### Monitor Live Application Logs

```bash
journalctl -u smartbin.service -f
```

Press `Ctrl+C` to exit live log monitoring.

---

## Inspect Source Files

The deployed application files can be inspected directly on the Raspberry Pi.

```bash
cd ~/smartbin
```

### Interactive Scanning Interface

```bash
less bin/smartbin-interactive-v2
```

### Hardware Controls

```bash
less hardware/smartbin_hardware_v2.py
```

### Scan Command

```bash
less /usr/local/bin/smartbin-scan
```

### Application Startup Script

```bash
less "$(find ~/smartbin -name 'start_smartbin.sh' -type f -print -quit)"
```

### Dual-Camera Application

```bash
less "$(find ~/smartbin -name 'live_camera_preview_v4.py' -type f -print -quit)"
```

### Persistent AI Worker

```bash
less "$(find ~/smartbin -name 'persistent_ai_worker.py' -type f -print -quit)"
```

### Hybrid Recognition

```bash
less "$(find ~/smartbin -name 'hybrid_identify_v2.py' -type f -print -quit)"
```

### Waste Classification

```bash
less "$(find ~/smartbin -name 'smartbin_finnish.py' -type f -print -quit)"
```

Press `q` after viewing each file.

If a file is missing, locate it before proceeding.

---

## How MobileCLIP-S0 Works

MobileCLIP-S0 is a pretrained image-text recognition model developed by Apple.

It uses an image encoder and a text encoder to represent images and descriptions in a shared embedding space.

The recognition approach compares captured images with predefined waste descriptions to identify the most relevant candidate.

The main recognition concept includes:

- Capturing two images of the same physical item.
- Preparing the images for model inference.
- Encoding predefined waste descriptions.
- Generating image embeddings.
- Comparing image and text embeddings.
- Combining recognition scores from both camera views.
- Selecting the highest-scoring candidate.
- Requesting additional verification when necessary.

The exact deployed score-combination and decision logic should be confirmed from the original application source files.

### Illustrative Python Implementation

The following example demonstrates the core MobileCLIP integration using its public API.

It is not a verbatim copy of the deployed SmartBin source files.

Run it from the project root with the required packages and model checkpoint available. Replace the example image paths with actual camera captures.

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

# Example waste descriptions.
# The deployed application uses its own descriptions.

labels = [
    'plastic packaging',
    'metal can',
    'glass jar',
    'cardboard box'
]

# Load images from both camera views.

images = torch.stack([
    preprocess(Image.open(path).convert('RGB'))
    for path in ['camera1.jpg', 'camera2.jpg']
])

with torch.inference_mode():

    text_features = model.encode_text(
        tokenizer(labels)
    )

    image_features = model.encode_image(images)

    text_features = torch.nn.functional.normalize(
        text_features,
        dim=-1
    )

    image_features = torch.nn.functional.normalize(
        image_features,
        dim=-1
    )

    scores = image_features @ text_features.T

    combined_scores = scores.mean(dim=0)

    best_index = combined_scores.argmax().item()

print(
    labels[best_index],
    combined_scores[best_index].item()
)
```

Similarity scores are not calibrated probabilities or measured system accuracy.

---

## Gemini API Integration

The hybrid recognition layer can request additional image analysis through Gemini when verification is needed.

This provides an additional recognition method for objects that are difficult to identify using local recognition alone.

The final identification is passed to the waste classification logic.

Local inference does not require internet access once the model and dependencies are installed. Gemini requests require internet connectivity and valid API credentials.

### Inspect Recognition-Related Code

```bash
grep -nEi 'mobileclip|encode_image|encode_text|argmax|threshold|gemini' \
  "$(find ~/smartbin -name 'hybrid_identify_v2.py' -type f -print -quit)"
```

Review the output privately because the deployed source code may contain sensitive configuration information.

The exact deployed API model, request format, activation threshold and error handling must be checked in the actual source code.

### API Security

- Never publish API keys.
- Never upload private environment files.
- Do not expose sensitive application logs.
- Review source files before publishing them.
- Configure API credentials according to the deployed application's settings.

---

## Waste Classification

Recognition and disposal guidance are separate responsibilities.

An object prediction alone does not establish its material or correct disposal route.

The system aims to identify the object, determine its material when possible and provide appropriate waste-sorting guidance.

### Waste Categories

| Waste Category | Finnish Name | Prototype Bin Colour |
|---|---|---|
| Plastic packaging | Muovipakkaukset | Yellow |
| Metal | Metalli | Blue |
| Cardboard packaging | Kartonkipakkaukset | Purple |
| Glass packaging | Lasipakkaukset | Green |
| Mixed waste | Sekajäte | Black |
| Unsorted / Unrecognised | Tunnistamaton jäte | White |
| Biowaste | Biojäte | Not specified |

The colours listed above represent the project team's prototype design choices, not an official universal Finnish waste-bin colour standard.

### Unidentified Waste

The system includes a separate unsorted category for objects that cannot be reliably identified.

Unidentified items should not automatically be classified as mixed waste.

When visually similar materials cannot be distinguished reliably, additional material information, packaging markings or user confirmation may be necessary.

Deposit-return packaging, hazardous waste, electrical equipment and other special waste items may require separate disposal guidance.

The prototype provides waste recognition and sorting guidance rather than mechanical waste sorting.

---

## Testing and Limitations

The team tested hardware, camera capture, recognition and the integrated scanning workflow during project development.

### Testing Areas

- Dual-camera image capture.
- Local image-text recognition.
- Additional cloud-based image analysis.
- Hardware controls.
- LCD display feedback.
- Integrated scanning workflow.
- Object and material identification.
- Waste classification.

### Current Limitations

- The system handles one physical waste item per scan.
- Lighting conditions can affect image quality.
- Visually similar materials may be difficult to distinguish.
- Incomplete or damaged labels can affect identification.
- Gemini verification does not guarantee correctness.
- Cloud-based verification requires internet connectivity.
- No verified overall accuracy figure is available for the final prototype.
- The prototype does not perform mechanical waste sorting.

---

## Project Demonstration

The AI SmartBin prototype was developed as a final project at Savonia University of Applied Sciences.

The following project flyer presents the scanning process, hardware specifications and waste recognition functionality.



<p align="center">
  <img src="./smartbin-flyer.png" alt="AI SmartBin technical project flyer" width="650">
</p>


<p align="center">
  <em>AI SmartBin — Final Project Demonstration, 2026.</em>
</p>

---

## Project Team

**Savonia University of Applied Sciences — IoT Project 1 2026**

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
- [PyTorch — Official Documentation](https://pytorch.org/docs/stable/index.html)
- [Finnish Waste Sorting Guidance — Kierratys.info](https://www.kierratys.info/)

---

## Repository Publication Note

This README documents the final architecture, technical implementation, hardware design, operational commands and an illustrative recognition example of the AI SmartBin project.

The original deployed source files, service configurations and dependency versions should be exported from the Raspberry Pi and reviewed before publication.

API keys, private credentials and sensitive configuration files must not be included in the public repository.

No license is currently assumed for team-authored source code. Applicable third-party licenses and copyright notices must be retained.

---

<p align="center">
  <strong>AI SmartBin</strong><br>
  Savonia University of Applied Sciences<br>
  IoT Project 1| 2026
</p>
