# Configuration file for Skin Cancer Segmentation Project
# Update paths and hyperparameters as needed

import os

# ============================================================================
# DATA CONFIGURATION
# ============================================================================

# Path to dataset root directory
# Download from: https://www.kaggle.com/datasets/tschandl/isic2018-challenge-task1-data-segmentation
BASE_PATH = "/path/to/isic2018/data"

# Training data paths
TRAIN_IMG_DIR = os.path.join(BASE_PATH, "ISIC2018_Task1-2_Training_Input")
TRAIN_MASK_DIR = os.path.join(BASE_PATH, "ISIC2018_Task1_Training_GroundTruth")

# Test data paths (if available)
TEST_IMG_DIR = os.path.join(BASE_PATH, "ISIC2018_Task1-2_Test_Input")
TEST_MASK_DIR = os.path.join(BASE_PATH, "ISIC2018_Task1_Test_GroundTruth")

# Train/Val split ratio
TRAIN_VAL_SPLIT = 0.8  # 80% train, 20% val
RANDOM_SEED = 42

# ============================================================================
# MODEL CONFIGURATION
# ============================================================================

# Model architecture
MODEL_NAME = "unet"
ENCODER_NAME = "resnet34"
ENCODER_WEIGHTS = "imagenet"  # None for random initialization
IN_CHANNELS = 3
OUT_CHANNELS = 1  # Binary segmentation (lesion vs background)
ACTIVATION = None  # None means raw logits, sigmoid applied in loss

# ============================================================================
# TRAINING CONFIGURATION
# ============================================================================

# Image preprocessing
IMAGE_SIZE = 256  # Input image size (256 x 256)
NORMALIZATION_MEAN = [0.485, 0.456, 0.406]  # ImageNet normalization
NORMALIZATION_STD = [0.229, 0.224, 0.225]

# Training hyperparameters
EPOCHS = 30
BATCH_SIZE = 16
LEARNING_RATE = 1e-4
WEIGHT_DECAY = 1e-5
GRADIENT_CLIP = None  # None to disable

# Data loading
NUM_WORKERS = 2  # Number of worker threads for data loading
PIN_MEMORY = True  # Use pinned memory for faster GPU transfer

# Loss function weights (Dice Loss + BCE Loss)
DICE_LOSS_WEIGHT = 0.5
BCE_LOSS_WEIGHT = 0.5

# Learning rate scheduler
SCHEDULER_TYPE = "ReduceLROnPlateau"  # or "StepLR", "CosineAnnealingLR"
SCHEDULER_PATIENCE = 5
SCHEDULER_FACTOR = 0.5
SCHEDULER_MIN_LR = 1e-6

# ============================================================================
# DATA AUGMENTATION
# ============================================================================

# Augmentation probabilities (0.0 to 1.0)
AUG_HFLIP_P = 0.5  # Horizontal flip
AUG_VFLIP_P = 0.5  # Vertical flip
AUG_ROTATE_P = 0.5  # Random 90 degree rotations
AUG_SHIFT_SCALE_ROTATE_P = 0.4  # Combined shift, scale, rotate
AUG_COLOR_JITTER_P = 0.3  # Color jittering
AUG_GAUSSIAN_NOISE_P = 0.2  # Gaussian noise

# Augmentation parameters
AUG_SHIFT_LIMIT = 0.1
AUG_SCALE_LIMIT = 0.1
AUG_ROTATE_LIMIT = 30

AUG_COLOR_BRIGHTNESS = 0.2
AUG_COLOR_CONTRAST = 0.2
AUG_COLOR_SATURATION = 0.2

# ============================================================================
# VALIDATION & EVALUATION
# ============================================================================

# Prediction threshold for binary mask
PREDICTION_THRESHOLD = 0.5

# Metrics
EVAL_METRICS = ["iou", "dice", "acc"]  # IoU, Dice Coefficient, Accuracy

# ============================================================================
# CHECKPOINT & LOGGING
# ============================================================================

# Model saving
CHECKPOINT_DIR = "./checkpoints"
BEST_MODEL_PATH = "./best_unet.pth"
SAVE_INTERVAL = 1  # Save checkpoint every N epochs

# Logging
LOG_DIR = "./logs"
LOG_INTERVAL = 10  # Log metrics every N batches
TENSORBOARD_LOGGING = True

# ============================================================================
# DEVICE & COMPUTATION
# ============================================================================

# GPU/CPU selection
DEVICE = "cuda"  # "cuda" or "cpu"
MIXED_PRECISION = False  # Enable mixed precision training (FP16)

# ============================================================================
# INFERENCE CONFIGURATION
# ============================================================================

# Inference settings
INFERENCE_BATCH_SIZE = 32
INFERENCE_THRESHOLD = 0.5

# ============================================================================
# DEBUG & TESTING
# ============================================================================

# Debug mode
DEBUG = False
DEBUG_BATCH_SIZE = 2  # Smaller batch for debugging

# Number of samples to use for quick testing (None = use all)
QUICK_TEST_SAMPLES = None

# Display training samples
SHOW_SAMPLE_IMAGES = True
NUM_SAMPLE_IMAGES = 4

# ============================================================================
# EARLY STOPPING
# ============================================================================

EARLY_STOPPING_PATIENCE = 10  # Stop if no improvement for N epochs
EARLY_STOPPING_METRIC = "val_iou"  # Monitor this metric

# ============================================================================
# NOTE: Update BASE_PATH to your local dataset path before running training
# ============================================================================
