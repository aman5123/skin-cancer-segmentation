# Frequently Asked Questions (FAQ)

## Installation & Setup

### Q: How do I install this project?
**A:** Follow the [INSTALL.md](INSTALL.md) guide for step-by-step instructions. For quick start:
```bash
git clone https://github.com/yourusername/skin-cancer-segmentation.git
cd skin-cancer-segmentation
pip install -r requirements.txt
```

### Q: Do I need a GPU?
**A:** No, but it's highly recommended. Training on CPU will be ~10-50x slower depending on your hardware. If you have a GPU:
- NVIDIA: CUDA 10.2+ is supported
- For CPU-only installation, PyTorch will automatically fall back to CPU

### Q: What are the minimum system requirements?
**A:**
- Python 3.7+
- 8GB RAM (16GB recommended)
- 20GB+ disk space (for dataset)
- GPU with 4GB+ VRAM (optional)

### Q: How do I verify my installation?
**A:** Run:
```bash
python verify_install.py
```

---

## Dataset

### Q: Where do I get the ISIC2018 dataset?
**A:** Download from [Kaggle - ISIC2018 Challenge](https://www.kaggle.com/datasets/tschandl/isic2018-challenge-task1-data-segmentation)

### Q: How much space does the dataset require?
**A:** ~5-7GB for extracted data

### Q: How do I configure the dataset path?
**A:** Edit `config.py`:
```python
BASE_PATH = "/your/path/to/isic2018"
```

### Q: Can I use ISIC2019 or ISIC2020 datasets?
**A:** The current code is designed for ISIC2018. ISIC2019/2020 have different structures, but you can adapt the data loading code in the notebook.

### Q: What if I don't have the full dataset?
**A:** You can test with a subset. The code will work with any number of images, though training will be less effective with fewer samples.

---

## Training

### Q: How long does training take?
**A:** 
- **GPU (RTX 3080)**: ~2-3 hours for 30 epochs
- **GPU (RTX 2060)**: ~5-8 hours
- **CPU**: ~50+ hours (not recommended)

### Q: How do I adjust training parameters?
**A:** Edit `config.py` or modify in the notebook:
```python
EPOCHS = 50  # More epochs
BATCH_SIZE = 8  # Reduce if out of memory
LEARNING_RATE = 5e-5  # Finer learning rate
```

### Q: I'm getting "CUDA out of memory" error
**A:** Reduce batch size or image size:
```python
# In config.py
BATCH_SIZE = 8  # Was 16
IMAGE_SIZE = 192  # Was 256
```

### Q: Can I resume training from a checkpoint?
**A:** Currently, you would need to modify the notebook to load the checkpoint. This feature will be added in future versions.

### Q: How do I track training progress?
**A:** The notebook prints metrics after each epoch. You can also visualize with TensorBoard:
```bash
tensorboard --logdir=logs
```

### Q: Why is validation IoU not improving?
**A:** Possible reasons:
- Learning rate too high/low
- Not enough training data
- Model architecture limitations
- Dataset preprocessing issues

Try:
- Reducing learning rate
- Training for more epochs
- Adjusting augmentation parameters

---

## Model & Results

### Q: What accuracy does this model achieve?
**A:**
- IoU: ~0.92
- Dice: ~0.95
- Accuracy: ~96%

(These are baseline results on ISIC2018 validation set)

### Q: Why is my IoU different from the paper results?
**A:** Differences can be due to:
- Different random seeds
- Hardware variations
- Different dataset preprocessing
- Implementation differences

Try setting `RANDOM_SEED = 42` for reproducibility.

### Q: Can I use this model for production?
**A:** This is a research model. For clinical use:
- Validate on independent test set
- Get medical review
- Implement proper error handling
- Add confidence thresholds
- Include disclaimer about limitations

### Q: How do I improve model performance?
**A:** Try these strategies:
1. Train for more epochs
2. Adjust learning rate
3. Try different architectures (DeepLabV3+, FPN)
4. Use more data augmentation
5. Ensemble multiple models
6. Use different pre-trained backbones

---

## Inference

### Q: How do I run inference on new images?
**A:** See the last cell in the notebook, or create a simple script:
```python
import torch
import cv2
from torchvision import transforms

# Load model
model.load_state_dict(torch.load("best_unet.pth"))
model.eval()

# Prepare image
img = cv2.imread("image.jpg")
img = torch.tensor(img).unsqueeze(0).to(device)

# Inference
with torch.no_grad():
    pred = model(img)
    mask = torch.sigmoid(pred) > 0.5
```

### Q: What image formats are supported?
**A:** Any format supported by OpenCV:
- JPG, PNG, BMP, TIFF, etc.
- Must be 3-channel RGB or convertible to it

### Q: Can I batch process images?
**A:** Yes, the inference loop processes batches. Adjust `INFERENCE_BATCH_SIZE` in config.py.

### Q: How do I export the model?
**A:** Convert to other formats:
```python
# TorchScript
script = torch.jit.script(model)
script.save("model.pt")

# ONNX
torch.onnx.export(model, dummy_input, "model.onnx")
```

---

## Troubleshooting

### Q: The notebook won't run
**A:** Ensure:
- Virtual environment is activated
- Jupyter kernel is correctly set
- All dependencies installed: `pip install -r requirements.txt`
- Dataset paths are correct in config.py

### Q: "No module named 'kaggle'"
**A:** Install it:
```bash
pip install kaggle
```

Set up Kaggle API credentials from Kaggle account settings.

### Q: Models won't load
**A:** Check:
- File path is correct
- Model file isn't corrupted (check file size ~100MB)
- Using same PyTorch version as when saved

### Q: Results look wrong
**A:** Verify:
- Image preprocessing (normalization)
- Mask binarization threshold
- Model was trained properly
- Input image format is correct

### Q: How do I debug the code?
**A:** 
1. Add print statements
2. Use Jupyter's `%debug` magic
3. Check logs directory
4. Reduce dataset size for quick testing

---

## Advanced

### Q: Can I use multi-GPU training?
**A:** Not in current implementation. Would require wrapping model with `DataParallel`:
```python
if torch.cuda.device_count() > 1:
    model = nn.DataParallel(model)
```

### Q: How do I implement custom loss functions?
**A:** Modify the loss function in the notebook:
```python
def custom_loss(pred, target):
    # Your implementation
    return loss
```

### Q: Can I add new evaluation metrics?
**A:** Yes, add functions before training loop:
```python
def custom_metric(pred, target):
    # Calculate metric
    return metric_value
```

### Q: How do I visualize model attention?
**A:** Use attention map visualization:
```python
# This requires additional implementation
# See examples in computer vision literature
```

### Q: Can I quantize the model?
**A:** PyTorch supports quantization:
```python
quantized_model = torch.quantization.quantize_dynamic(model, {torch.nn.Linear}, dtype=torch.qint8)
```

---

## Performance & Optimization

### Q: How can I speed up training?
**A:**
- Use GPU instead of CPU
- Increase batch size (if memory allows)
- Use mixed precision: `MIXED_PRECISION = True`
- Reduce image size (256 → 192)
- Use fewer workers: `NUM_WORKERS = 0`

### Q: How can I reduce memory usage?
**A:**
- Decrease batch size
- Decrease image size
- Use gradient accumulation
- Clear cache: `torch.cuda.empty_cache()`

### Q: Can I do distributed training?
**A:** Not in current implementation. Would require using `torch.distributed`.

---

## Contributing & Support

### Q: How do I contribute?
**A:** See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Q: How do I report bugs?
**A:** Create an issue on GitHub with:
- Detailed description
- Steps to reproduce
- Error message/log
- System info (OS, Python version, GPU)

### Q: Where can I get help?
**A:**
- Check [INSTALL.md](INSTALL.md) for setup help
- Review issue tracker
- Create new GitHub issue
- Check discussion section

---

## Citation

### Q: How do I cite this project?
**A:**
```bibtex
@misc{skin_cancer_segmentation_2024,
  author = {Your Name},
  title = {Skin Cancer Segmentation on ISIC2018 Dataset},
  year = {2024},
  publisher = {GitHub},
  howpublished = {\url{https://github.com/yourusername/skin-cancer-segmentation}}
}
```

---

## Other

### Q: Is this for research or production?
**A:** Currently for research and educational purposes. For production/clinical use, additional validation and regulatory compliance is required.

### Q: Can I use this commercially?
**A:** Yes, under the MIT License. See [LICENSE](LICENSE) file.

### Q: What are the limitations?
**A:**
- Trained on ISIC2018 only
- May not generalize to other datasets
- Not validated on diverse skin types
- Requires properly dermoscopic images
- Should not be used for clinical diagnosis

### Q: Will there be updates?
**A:** Yes! Check [CHANGELOG.md](CHANGELOG.md) for planned features.

---

**Last Updated**: 2024  
**Have a question not listed here?** Create an [issue](https://github.com/yourusername/skin-cancer-segmentation/issues) on GitHub!
