# Installation Guide

Detailed step-by-step instructions for setting up the project.

## System Requirements

- **OS**: Linux, macOS, or Windows
- **Python**: 3.7 or higher
- **GPU**: NVIDIA GPU with CUDA 10.2+ (optional but recommended)
- **RAM**: 8GB minimum, 16GB+ recommended
- **Disk Space**: 20GB+ for dataset and models

## Option 1: Quick Start (Recommended)

### 1. Prerequisites
- Install Python 3.7+ from [python.org](https://www.python.org/downloads/)
- (Optional) Install CUDA Toolkit from [nvidia.com](https://developer.nvidia.com/cuda-downloads)

### 2. Clone Repository
```bash
git clone https://github.com/yourusername/skin-cancer-segmentation.git
cd skin-cancer-segmentation
```

### 3. Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On Linux/macOS
python -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

### 5. Verify Installation
```bash
python -c "import torch; import segmentation_models_pytorch; print('Installation successful!')"
```

## Option 2: Using Conda

### 1. Install Miniconda/Anaconda
Download from [conda.io](https://docs.conda.io/projects/conda/en/latest/user-guide/install/index.html)

### 2. Create Conda Environment
```bash
conda create -n skin-seg python=3.9
conda activate skin-seg
```

### 3. Install PyTorch (with CUDA support)
```bash
# For CUDA 11.8
conda install pytorch torchvision pytorch-cuda=11.8 -c pytorch -c nvidia

# For CPU only
conda install pytorch torchvision cpuonly -c pytorch
```

### 4. Install Other Dependencies
```bash
pip install -r requirements.txt
```

## Option 3: Development Setup

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/skin-cancer-segmentation.git
cd skin-cancer-segmentation
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install in Development Mode
```bash
pip install -e ".[dev]"
```

### 4. Install Pre-commit Hooks (optional)
```bash
pip install pre-commit
pre-commit install
```

## GPU Setup

### NVIDIA CUDA Setup

1. **Check GPU Availability**
```bash
python -c "import torch; print(torch.cuda.is_available())"
```

2. **Install CUDA Toolkit** (if not already installed)
   - Visit [NVIDIA CUDA Downloads](https://developer.nvidia.com/cuda-downloads)
   - Install matching your OS and GPU

3. **Verify CUDA**
```bash
python -c "import torch; print(torch.cuda.get_device_name(0))"
```

### Troubleshooting GPU Issues

If GPU is not detected:
```bash
# Reinstall PyTorch with CUDA support
pip uninstall torch torchvision
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

## Dataset Setup

### 1. Download Dataset
- Download ISIC2018 from [Kaggle](https://www.kaggle.com/datasets/tschandl/isic2018-challenge-task1-data-segmentation)
- Or use Kaggle API:
```bash
kaggle datasets download -d tschandl/isic2018-challenge-task1-data-segmentation
unzip isic2018-challenge-task1-data-segmentation.zip
```

### 2. Configure Paths
Edit `config.py`:
```python
BASE_PATH = "/path/to/your/isic2018/data"
TRAIN_IMG_DIR = BASE_PATH + "/ISIC2018_Task1-2_Training_Input"
TRAIN_MASK_DIR = BASE_PATH + "/ISIC2018_Task1_Training_GroundTruth"
```

### 3. Verify Dataset
```bash
python -c "
import os
img_dir = '/path/to/ISIC2018_Task1-2_Training_Input'
mask_dir = '/path/to/ISIC2018_Task1_Training_GroundTruth'
print(f'Images: {len(os.listdir(img_dir))}')
print(f'Masks: {len(os.listdir(mask_dir))}')
"
```

## Jupyter Notebook Setup

### 1. Install Jupyter
```bash
pip install jupyter ipykernel
```

### 2. Add Environment to Jupyter
```bash
python -m ipykernel install --user --name skin-seg --display-name "Python (skin-seg)"
```

### 3. Launch Jupyter
```bash
jupyter notebook
```

Select kernel "Python (skin-seg)" when opening the notebook.

## Docker Setup (Optional)

### 1. Build Docker Image
```bash
docker build -t skin-cancer-seg .
```

### 2. Run Docker Container
```bash
docker run --gpus all -v /path/to/data:/data -it skin-cancer-seg
```

## Common Installation Issues

### Issue: "ModuleNotFoundError: No module named 'torch'"
**Solution:**
```bash
pip uninstall torch torchvision
pip install torch torchvision
```

### Issue: "CUDA out of memory"
**Solution:**
- Reduce `BATCH_SIZE` in config.py
- Reduce `IMAGE_SIZE` (256 → 192)
- Use CPU-only version temporarily

### Issue: "No module named 'segmentation_models_pytorch'"
**Solution:**
```bash
pip install segmentation-models-pytorch
```

### Issue: "Cannot import cv2"
**Solution:**
```bash
pip install opencv-python
```

### Issue: "OpenCV(4.5.2): error: (-215:Assertion failed)"
**Solution:**
Update OpenCV:
```bash
pip install --upgrade opencv-python
```

## Verify Installation

Run this verification script:

```python
# verify_install.py
import sys

packages = {
    'torch': 'PyTorch',
    'torchvision': 'TorchVision',
    'cv2': 'OpenCV',
    'segmentation_models_pytorch': 'Segmentation Models PyTorch',
    'albumentations': 'Albumentations',
    'numpy': 'NumPy',
    'sklearn': 'Scikit-learn',
    'matplotlib': 'Matplotlib',
    'tqdm': 'tqdm',
}

failed = []
for package, name in packages.items():
    try:
        __import__(package)
        print(f"✓ {name}")
    except ImportError:
        print(f"✗ {name}")
        failed.append(name)

if failed:
    print(f"\nFailed to import: {', '.join(failed)}")
    sys.exit(1)
else:
    print("\n✓ All dependencies installed successfully!")
    
import torch
print(f"CUDA available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU: {torch.cuda.get_device_name(0)}")
```

Run it:
```bash
python verify_install.py
```

## Next Steps

1. Download and configure the ISIC2018 dataset
2. Update `config.py` with your data paths
3. Open `skin-segmentaion.ipynb` in Jupyter
4. Run the training cells
5. Check results in the notebook

## Getting Help

- Check [FAQ.md](FAQ.md) for common questions
- Review [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines
- Open an issue on [GitHub](https://github.com/yourusername/skin-cancer-segmentation/issues)

---

**Last Updated**: 2024  
**Version**: 1.0.0
