# 🚁 DroneFace Detection Research - YOLOv26

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)](https://pytorch.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> Advanced face detection and tracking system for drone imagery using state-of-the-art YOLOv26 architecture

## 📋 Overview

This research project focuses on developing and optimizing face detection algorithms specifically designed for drone-captured imagery. The system leverages YOLOv26's advanced architecture to achieve high accuracy in challenging aerial surveillance scenarios.

### Key Features

- 🎯 **High-Precision Detection**: Optimized YOLOv26 model for aerial face detection
- 🔄 **Real-time Tracking**: Multi-object tracking capabilities for drone footage
- 📊 **Comprehensive Evaluation**: Extensive testing on multiple drone datasets
- 🚀 **Performance Optimized**: Efficient inference for edge deployment
- 📈 **Super Resolution**: Enhanced image quality for better detection

## 🏗️ Project Structure

```
DroneFace-Research-Yolo26v/
├── Learn/Drone_Face_Research/     # Main research implementation
│   ├── 02_dataset_prep.ipynb      # Dataset preparation pipeline
│   ├── 03_model_training.ipynb    # Model training workflows
│   ├── 04_super_resolution.ipynb  # Image enhancement techniques
│   ├── 05_tracking.ipynb          # Object tracking implementation
│   ├── 06_evaluation.ipynb        # Performance evaluation
│   ├── datasets/                  # Training and testing datasets
│   ├── docs/                      # Documentation and guides
│   └── future_improvements/       # Planned enhancements
├── paper/                         # Research paper and figures
└── README.md                      # This file
```

## 🚀 Getting Started

### Prerequisites

```bash
Python 3.8+
PyTorch 2.0+
CUDA 11.8+ (for GPU acceleration)
```

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/prodhan2/DroneFace-Research-Yolo26v.git
cd DroneFace-Research-Yolo26v
```

2. **Create virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Quick Start

```bash
# Navigate to research directory
cd Learn/Drone_Face_Research

# Run training
python train_yolo26_combined.py --config config.yaml

# Check training status
python check_training_status.py
```

## 📊 Datasets

This project utilizes multiple drone-based face detection datasets:

- **AreoFace-RU**: Aerial face detection dataset
- **VisDrone**: Large-scale drone imagery dataset
- **WIDER Face**: General face detection benchmark
- **Real-world Test Set**: Custom collected drone footage

## 🎯 Model Performance

| Model | Dataset | mAP@0.5 | FPS |
|-------|---------|---------|-----|
| YOLOv26-Base | AreoFace | TBD | TBD |
| YOLOv26-Fine-tuned | Combined | TBD | TBD |

*Results will be updated as training completes*

## 📖 Documentation

Detailed documentation is available in the `Learn/Drone_Face_Research/docs/` directory:

- [Training Guide](Learn/Drone_Face_Research/START_FINE_TUNING.md)
- [Quick Start](Learn/Drone_Face_Research/QUICK_START_FINE_TUNING.md)
- [Results Analysis](Learn/Drone_Face_Research/FINAL_RESULTS_ANALYSIS.md)
- [Next Steps](Learn/Drone_Face_Research/NEXT_STEPS_ROADMAP.md)

## 🔬 Research Paper

The research paper and related materials are available in the `paper/` directory, including:

- Full paper manuscript
- Experimental results
- Architecture diagrams
- Performance visualizations

## 🛠️ Development

### Training Custom Models

```bash
# Prepare your dataset
python combine_datasets.py

# Create train/val split
python create_train_split.py

# Start training
python train_yolo26_combined.py
```

### Evaluation

```bash
# Run evaluation on test set
jupyter notebook 06_evaluation.ipynb
```

## 📈 Future Improvements

See [NEXT_STEPS_ROADMAP.md](Learn/Drone_Face_Research/NEXT_STEPS_ROADMAP.md) for planned enhancements and research directions.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Sujan Prodhan**
- Email: prodhan238@gmail.com
- GitHub: [@prodhan2](https://github.com/prodhan2)

## 🙏 Acknowledgments

- YOLOv26 architecture and pretrained models
- AreoFace-RU dataset contributors
- VisDrone dataset team
- Open-source computer vision community

## 📧 Contact

For questions or collaboration opportunities, please reach out via:
- Email: prodhan238@gmail.com
- GitHub Issues: [Create an issue](https://github.com/prodhan2/DroneFace-Research-Yolo26v/issues)

---

⭐ If you find this research useful, please consider giving it a star!
