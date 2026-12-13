

# AI-SmartBin

### AI SmartBin — MobileCLIP-S0 + Gemini API

**Savonia University of Applied Sciences | IoT Project 1 | 2026**

### Project Team

<table>
  <tr>
    <td align="center">
      <a href="https://github.com/AmritSingh-987">
        <img src="https://github.com/AmritSingh-987.png" width="70" alt="Amrit Singh"><br>
        <b>Amrit Singh</b>
      </a>
    </td>
    <td align="center">
      <a href="https://github.com/MDAnwarHossen">
        <img src="https://github.com/MDAnwarHossen.png" width="70" alt="Md Anwar Hossen"><br>
        <b>Md Anwar Hossen</b>
      </a>
    </td>
    <td align="center">
      <a href="https://github.com/mdparvez-alam">
        <img src="https://github.com/mdparvez-alam.png" width="70" alt="Md Parvez Alam"><br>
        <b>Md Parvez Alam</b>
      </a>
    </td>
    <td align="center">
      <a href="https://github.com/talalkhanlive-cmd">
        <img src="https://github.com/talalkhanlive-cmd.png" width="70" alt="Talal Khan"><br>
        <b>Talal Khan</b>
      </a>
    </td>
    <td align="center">
      <a href="https://github.com/Mario-Gozie">
        <img src="https://github.com/Mario-Gozie.png" width="70" alt="Chigozirim Oguedoihu"><br>
        <b>Chigozirim Oguedoihu</b>
      </a>
    </td>
  </tr>
</table>

Intelligent waste recognition and sorting guidance system using Raspberry Pi 5, Ubuntu, dual IMX219 cameras, MobileCLIP-S0, Gemini API and Python.

**Project status: Completed — December 2026**

---





## Project Overview

AI SmartBin is a Raspberry Pi-based waste recognition and sorting guidance prototype. It combines dual-camera computer vision, local image-text recognition and conditional cloud-based verification to help users identify waste and select an appropriate disposal category in Finland.

The system identifies individual waste items, recognises their materials when possible and provides sorting guidance through an integrated LCD display.

The team completed the prototype development, hardware and software integration, practical testing and final project demonstration in December 2026.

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
| Ubuntu | Operating system deployed on Raspberry Pi 5 |
| Python | Main application development |
| PyTorch | Local model inference |
| MobileCLIP-S0 | Image-text recognition |
| Gemini API | Additional image analysis |
| Bash | Application startup and operational scripts |
| systemd | Background service management |
| Unix sockets | Inter-process communication |
| libcamera | Camera discovery, configuration and capture |
| GStreamer | Camera streaming and multimedia processing |
| GStreamer libcamera plugin (`libcamerasrc`) | Integration of libcamera with GStreamer pipelines |
| Python camera integration | Camera capture, preview and image transfer to recognition logic |
| YOLOv8 and YOLO26 | Experimental model training and evaluation during development |

### Ubuntu and IMX219 Camera Dependencies

The prototype runs Ubuntu on Raspberry Pi 5 and uses two IMX219 CSI camera modules. The camera software stack combines libcamera and GStreamer for camera access, capture and preview within the Python application.

| Dependency or component | Purpose |
|---|---|
| `libcamera` | Linux camera framework for sensor configuration and image capture |
| `gstreamer1.0-libcamera` | Provides the `libcamerasrc` GStreamer element |
| `gstreamer1.0-tools` | Pipeline inspection and diagnostic commands |
| `gstreamer1.0-plugins-base` / `gstreamer1.0-plugins-good` | Common multimedia pipeline elements |
| `python3-gi` / `gir1.2-gstreamer-1.0` | Python GObject and GStreamer bindings, where used by the application |
| PyTorch, MobileCLIP and Pillow | Local recognition and image preprocessing |

We used libcamera and GStreamer to configure and operate the IMX219 cameras on Ubuntu. The commands below show how we inspected the camera environment.

```bash
cat /etc/os-release
python3 --version
gst-inspect-1.0 libcamerasrc
gst-device-monitor-1.0 Video/Source
```

### Hardware Setup


<p align="center">
  <img src="./hardware-setup.jpeg" alt="Raspberry Pi 5 and dual IMX219 camera setup" width="850">
</p>

<p align="center">
  <em>Raspberry Pi 5 enclosure, dual IMX219 cameras and custom 3D-printed camera mounting structures.</em>
</p>

---

## AI Model Development and Evaluation

Before completing our final AI SmartBin, **we trained and tested multiple YOLO models with different waste datasets**. Our goal was to identify waste accurately using the two IMX219 cameras on our Raspberry Pi 5. We learned that good results during dataset evaluation did not necessarily mean reliable recognition in our actual dual-camera prototype.

### Models We Trained and Tested

| Approach | What we did | Results and observations |
|---|---|---|
| YOLOv8n with TACO | We trained and evaluated a waste-object detection model. | Our recorded validation results included **mAP50 ≈ 0.151** and **recall ≈ 0.143**. These are detection metrics, not classification accuracy. |
| YOLOv8n-cls with RealWaste | A team member trained a nine-class waste classification model using the RealWaste dataset. | During dataset-based testing, we obtained approximately **80–90% accuracy**. Recognition with images from our two Raspberry Pi cameras was much less reliable. |
| YOLO26 | We tried another YOLO model and tested its predictions on practical waste images. | We experienced incorrect or inconsistent predictions, including plastic-bottle examples. We do not have a verified overall accuracy figure for this experiment. |
| Other waste datasets | We prepared and trained models on different datasets to improve recognition. | Changing datasets did not fully resolve our practical camera-recognition difficulties. |
| MobileCLIP-S0 | We integrated Apple's pretrained image-text model with our own waste-item descriptions. | We selected it as the local recognition component of our completed prototype. |
| MobileCLIP-S0 + Gemini API | We added conditional cloud-based image analysis when additional verification was needed. | This became our final Interactive V2 recognition workflow. |

### YOLOv8n-cls and RealWaste: Dataset Results vs. Our Cameras

One of our team members trained **YOLOv8n-cls using the RealWaste dataset**. During dataset testing, we obtained approximately **80–90% accuracy**, but this result did not carry over to our real dual-camera setup.

When we tried to recognize waste using our **actual dual-camera setup**, the results were much less reliable. During integration and camera-image testing, objects were frequently misclassified. We tried other datasets and YOLO approaches, but could not achieve consistently dependable recognition from the two camera views.

### Why We Chose Our Final Recognition System

After our YOLO experiments, **we implemented MobileCLIP-S0 with conditional Gemini API verification**. MobileCLIP-S0 runs locally on our Raspberry Pi 5 and compares images from both cameras with the **78 waste-item descriptions** defined in `smartbin_finnish.py`. When our application determines that additional verification is needed, it can request image analysis from Gemini.

We used a **pretrained MobileCLIP-S0** model rather than training it from scratch. YOLO26 was part of our experiments, not the final Interactive V2 recognition workflow.

We tested the completed MobileCLIP-S0 and Gemini workflow with real waste items. We did not establish an overall accuracy percentage for the final prototype.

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

### Repository Structure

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
├── final-prototype.jpeg
├── hardware-setup.jpeg
└── smartbin-flyer.png
```

---

## Running the Existing Prototype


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
gst-inspect-1.0 libcamerasrc
gst-device-monitor-1.0 Video/Source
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

In `hybrid_identify_v2.py`, we normalize image and text features, calculate similarity scores, combine the two camera score vectors and select the highest-ranked candidate.

### Illustrative Python Implementation

The following example demonstrates the core MobileCLIP integration using its public API.

It is not a verbatim copy of the deployed SmartBin source files.

This simplified example illustrates the local recognition approach; our full application also handles camera capture, persistent processing, verification and sorting guidance.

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
| Biowaste | Biojäte | Purple |
| Glass packaging | Lasipakkaukset | Green |
| Mixed waste | Sekajäte | Black |
| Unsorted / Unrecognised | Tunnistamaton jäte | White |
| Cardboard packaging | Kartonkipakkaukset | Not specified |

The colours listed above represent the project team's prototype design choices, not an official universal Finnish waste-bin colour standard.

### Unidentified Waste

The system includes a separate unsorted category for objects that cannot be reliably identified.

Unidentified items should not automatically be classified as mixed waste.

When visually similar materials cannot be distinguished reliably, additional material information, packaging markings or user confirmation may be necessary.

Deposit-return packaging, hazardous waste, electrical equipment and other special waste items may require separate disposal guidance.

The prototype provides waste recognition and sorting guidance rather than mechanical waste sorting.

---

## Testing, Difficulties and Limitations

We tested camera capture, trained models, the local AI worker, optional Gemini verification, hardware controls, the LCD display and the complete interactive scanning process. Along the way, we faced several practical challenges.

### Difficulties We Faced

### 1. Training different datasets

Preparing datasets, training YOLO models and evaluating predictions required repeated experiments. Results from training or held-out datasets did not always translate into reliable recognition of objects captured by our own cameras.

### 2. Raspberry Pi camera setup

Initially, our IMX219 cameras did not work as expected on Ubuntu. We tried different camera libraries, dependencies and configurations before we were able to capture images and run the preview using our working libcamera/GStreamer setup.

### 3. 3D modelling and physical design

We had to revise and adjust the camera supports, Raspberry Pi stand and enclosure to obtain a usable final prototype. Getting the physical layout and camera positioning right took multiple attempts.

### 4. Raspberry Pi storage limitations

Training and testing different datasets and keeping model files filled the Raspberry Pi storage. We had to manage available space while continuing development.

### 5. Hard-plastic coffee cups

Some hard-plastic coffee cups were identified as cardboard or other plastic-related categories. Their appearance and packaging made material classification difficult.

### 6. Wrapped metal items

Metal objects with paper or plastic wrapping were sometimes predicted as plastic or cardboard instead of metal. This showed why visible packaging alone is not always enough to determine the underlying material.

### 7. Dual-camera consistency

Different camera views sometimes produced conflicting recognition results. We continued adjusting the camera setup and recognition workflow to improve practical usability.

### Final Prototype Limitations

- We scan **one physical waste item at a time**.
- Similar-looking materials and wrapped objects can still be misidentified.
- Lighting, camera positioning and incomplete packaging markings can affect recognition.
- Gemini verification requires internet access and does not guarantee a correct result.
- We do not have a verified overall accuracy percentage for the final MobileCLIP-S0 + Gemini system.
- The current prototype **provides identification and sorting guidance only**. It does **not** rotate waste into bins, use a robotic arm or mechanically sort items.

---

## Future Development

Our completed project is a recognition-and-guidance prototype. In a future version, we would like to develop it into an **automated physical sorting system**:

### 1. Motorized sorting mechanism

Design and 3D-print a rotating mechanism driven by a motor so that, after a reliable waste-category decision, the item can be directed toward the appropriate bin without the user manually placing it there.

### 2. Robotic arm integration

Explore adding a robotic arm that picks up the scanned item and places it into the correct bin after recognition and classification are complete.

### 3. Improved recognition and verification

Collect more images from our actual dual-camera setup, especially for hard-plastic cups, wrapped metal items and visually ambiguous materials, and evaluate the system on a labeled test set.

### 4. Safety and error handling

Before enabling mechanical sorting, design safeguards for unknown items, uncertain classifications and items that the mechanism cannot safely handle.

**These are proposed future features, not functions implemented in our completed 2026 prototype.**

---

## Project Demonstration

We completed our AI SmartBin prototype for the final demonstration of IoT Project 1 at Savonia University of Applied Sciences in December 2026.

The following project flyer presents the scanning process, hardware specifications and waste recognition functionality.



<p align="center">
  <img src="./smartbin-flyer.png" alt="AI SmartBin technical project flyer" width="650">
</p>


<p align="center">
  <em>AI SmartBin — Final Project Demonstration, 2026.</em>
</p>

---

## Project Team and Roles:-
### Team Members

1. Amrit Singh
2. Md Anwar Hossen
3. Parvez Alam
4. Talal Khan
5. Chigozirim Oguedoihu

We worked collaboratively across hardware, software, AI model training, 3D modelling, integration, testing and documentation.


### AI, Software, Operating System and Camera Team — Amrit Singh and Md Anwar Hossen

Together, we worked on the software and AI-related parts of SmartBin, including:

- Installing and configuring **Ubuntu** on Raspberry Pi 5.
- Installing, troubleshooting and testing the **IMX219 camera dependencies**, including libcamera and GStreamer integration.
- Configuring and testing the dual-camera preview, capture workflow and camera settings.
- Training and evaluating experimental AI models with different datasets, including **YOLOv8 and YOLO26**.
- Installing and configuring **MobileCLIP-S0** and the persistent AI worker.
- Integrating the **Gemini API** for additional image analysis when required.
- Connecting recognition software with the camera workflow, LCD display and other application components.
- Participating in practical recognition testing, troubleshooting, accuracy evaluation and final integration.
- Supporting prototype and 3D-design work where needed.

### Hardware, Camera Mounting and 3D Design Team — Parvez Alam and Talal Khan

Together, we worked on the physical prototype and hardware integration, including:

- Configuring and integrating the **Raspberry Pi 5**, LCD display, IMX219 cameras and related components.
- Designing and refining the **3D models** for the Raspberry Pi stand, camera mounts and complete enclosure.
- Assembling the physical prototype and adjusting component and camera positions.
- Troubleshooting hardware and helping test the cameras, display and controls.
- Supporting hardware/software integration and preparation for the final demonstration.

### Project Coordination, Documentation and Technical Support — Chigozirim Oguedoihu

Chigozirim contributed across project coordination and technical development, including:

- Coordinating team activities, schedules, project tasks and final deliverables.
- Preparing and maintaining technical reports and project documentation.
- Communicating with teachers and incorporating project feedback.
- **Helping with hardware development**, prototype assembly and practical testing.
- **Supporting AI model training and testing** alongside other team members.
- Assisting with software-related work, troubleshooting and integration where needed.
- Helping organize and prepare our completed prototype for the final demonstration.

---

## Technical References

- [Ubuntu on Raspberry Pi](https://ubuntu.com/raspberry-pi)
- [libcamera — Official Documentation](https://libcamera.org/)
- [GStreamer — Official Documentation](https://gstreamer.freedesktop.org/documentation/)
- [Ultralytics YOLOv8](https://docs.ultralytics.com/models/yolov8/)
- [Ultralytics YOLO26](https://docs.ultralytics.com/models/yolo26/)

- [Apple MobileCLIP — Source Code and Model Documentation](https://github.com/apple/ml-mobileclip)
- [Google Gemini API — Official Documentation](https://ai.google.dev/gemini-api/docs)
- [Raspberry Pi — Camera Software Documentation](https://www.raspberrypi.com/documentation/computers/camera_software.html)
- [PyTorch — Official Documentation](https://pytorch.org/docs/stable/index.html)
- [Finnish Waste Sorting Guidance — Kierratys.info](https://www.kierratys.info/)

---

<p align="center">
  <strong>AI SmartBin</strong><br>
  Savonia University of Applied Sciences<br>
  IoT Project 1 | 2026
</p>
