# Skin Cancer Segmentation on ISIC2018 Dataset

A deep learning project for automated skin lesion segmentation using U-Net with a ResNet34 backbone trained on the ISIC2018 Challenge dataset.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-1.9+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## Overview

This project implements a U-Net based segmentation model for detecting and delineating skin lesions (melanoma, nevus, etc.) in dermoscopic images. The model achieves high accuracy using:

- **Architecture**: U-Net with ResNet34 ImageNet pre-trained backbone
- **Dataset**: ISIC2018 Challenge Task 1-2 (2,594 training images)
- **Loss Function**: Combined Dice Loss + BCE with Logits (50/50 weighted)
- **Image Size**: 256×256 pixels
- **Batch Size**: 16
- **Optimizer**: Adam (lr=1e-4, weight_decay=1e-5)

## Project Structure

```
skin-cancer-segmentation/
│
├── skin-segmentaion.ipynb       # Main training notebook
├── best_unet.pth                # Pre-trained model weights
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git ignore rules
└── LICENSE                      # MIT License
```

## Dataset

- **Source**: [ISIC2018 Challenge - Task 1-2](https://challenge2018.isic-archive.com/)
- **Training Images**: 2,594 dermoscopic images (.jpg)
- **Ground Truth Masks**: Binary segmentation masks (.png)
- **Image Resolution**: Variable, resized to 256×256 during training
- **Train/Val Split**: 80/20

### Dataset Structure
```
ISIC2018_Task1-2_Training_Input/
├── ISIC_0000000.jpg
├── ISIC_0000001.jpg
└── ...

ISIC2018_Task1_Training_GroundTruth/
├── ISIC_0000000_segmentation.png
├── ISIC_0000001_segmentation.png
└── ...
```

Download the dataset from [Kaggle - ISIC2018 Challenge](https://www.kaggle.com/datasets/tschandl/isic2018-challenge-task1-data-segmentation)

## Installation

### Requirements
- Python 3.7+
- CUDA 10.2+ (for GPU acceleration)
- pip

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/skin-cancer-segmentation.git
cd skin-cancer-segmentation
```

2. **Create virtual environment (recommended)**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## Usage

### Training

1. **Prepare the dataset**:
   - Download ISIC2018 dataset from Kaggle
   - Update the data paths in the notebook:
   ```python
   BASE = "/path/to/isic2018/data"
   TRAIN_IMG = BASE + "/ISIC2018_Task1-2_Training_Input"
   TRAIN_MASK = BASE + "/ISIC2018_Task1_Training_GroundTruth"
   ```

2. **Run the notebook**:
```bash
jupyter notebook skin-segmentaion.ipynb
```

3. **Training Configuration** (adjustable in notebook):
   - Epochs: 30
   - Batch Size: 16
   - Learning Rate: 1e-4
   - Image Size: 256×256

### Inference

Load the pre-trained model and run inference on new images:

```python
import torch
import segmentation_models_pytorch as smp

# Load model
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = smp.Unet(
    encoder_name="resnet34",
    encoder_weights="imagenet",
    in_channels=3,
    classes=1,
    activation=None
)
model.load_state_dict(torch.load("best_unet.pth", map_location=device))
model = model.to(device).eval()

# Run inference
with torch.no_grad():
    predictions = model(input_image)
    segmentation_mask = torch.sigmoid(predictions) > 0.5
```

## Model Performance

### Metrics
- **Best IoU (Intersection over Union)**: ~0.92
- **Dice Score**: ~0.95
- **Validation Accuracy**: ~96%

### Results Visualization

The notebook generates training curves showing:
- Training Loss (Dice + BCE combined)
- Validation IoU Score
- Validation Dice Score

Example predictions on validation set:
- Original dermoscopic image
- Ground truth segmentation mask
- Model predicted mask

## Data Augmentation

Applied augmentations during training:
- Random horizontal/vertical flips
- Random rotations (90°)
- Shift, scale, and rotation (30°)
- Color jittering (brightness, contrast, saturation)
- Gaussian noise
- ImageNet normalization (mean: [0.485, 0.456, 0.406], std: [0.229, 0.224, 0.225])

## Key Features

✅ **Pre-trained backbone**: ResNet34 ImageNet weights  
✅ **Efficient architecture**: U-Net with encoder-decoder design  
✅ **Robust loss function**: Combined Dice + BCE  
✅ **Learning rate scheduler**: ReduceLROnPlateau for adaptive learning  
✅ **Data augmentation**: Comprehensive augmentation pipeline  
✅ **GPU acceleration**: CUDA support for faster training  
✅ **Reproducible**: Fixed random seed for consistency  

## Dependencies

See [requirements.txt](requirements.txt) for complete list:
- torch
- torchvision
- segmentation-models-pytorch
- albumentations
- opencv-python
- numpy
- scikit-learn
- matplotlib
- tqdm

## Evaluation Metrics

### Dice Coefficient
$$\text{Dice} = \frac{2|X \cap Y|}{|X| + |Y|}$$

### Intersection over Union (IoU)
$$\text{IoU} = \frac{|X \cap Y|}{|X \cup Y|}$$

Where X = predicted mask and Y = ground truth mask

## Troubleshooting

### CUDA Out of Memory
- Reduce batch size: Change `batch_size=16` to `batch_size=8`
- Reduce image size: Change `A.Resize(256, 256)` to `A.Resize(192, 192)`

### Slow Training
- Ensure GPU is being used: Check `device = torch.device(...)`
- Use DataLoader with more workers: Change `num_workers=2` to `num_workers=4`

### Data Loading Issues
- Verify dataset paths are correct
- Check image/mask file extensions match (.jpg for images, .png for masks)
- Ensure image and mask names correspond correctly

## Future Improvements

- [ ] Test on ISIC2019, ISIC2020 datasets
- [ ] Try other architectures (DeepLabV3+, FPN)
- [ ] Implement 3-class segmentation (skin type classification)
- [ ] Add data augmentation techniques (MixUp, CutMix)
- [ ] Deploy as REST API with FastAPI
- [ ] Create inference script for batch processing

## References

- U-Net: [Ronneberger et al., 2015](https://arxiv.org/abs/1505.04597)
- ISIC Archive: https://www.isic-archive.com/
- Segmentation Models PyTorch: https://github.com/qubvel/segmentation_models.pytorch
- ISIC 2018 Challenge: https://challenge2018.isic-archive.com/

## Author

Your Name / Your GitHub Handle

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Citation

If you use this project in your research, please cite:

```bibtex
@misc{skin_cancer_segmentation_2024,
  author = {Your Name},
  title = {Skin Cancer Segmentation on ISIC2018 Dataset},
  year = {2024},
  publisher = {GitHub},
  howpublished = {\url{https://github.com/yourusername/skin-cancer-segmentation}}
}
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Acknowledgments

- ISIC Archive for providing the dataset
- PyTorch and segmentation_models_pytorch communities
- University/Institution (if applicable)

---

**Last Updated**: 2024  
**Status**: Active Development
