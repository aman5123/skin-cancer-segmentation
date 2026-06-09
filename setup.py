from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="skin-cancer-segmentation",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Deep learning model for skin cancer lesion segmentation on ISIC2018 dataset",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/skin-cancer-segmentation",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Healthcare Industry",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Medical Science Apps.",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
    python_requires=">=3.7",
    install_requires=[
        "torch>=1.9.0",
        "torchvision>=0.10.0",
        "segmentation-models-pytorch>=0.3.0",
        "albumentations>=1.1.0",
        "opencv-python>=4.5.0",
        "numpy>=1.19.0",
        "scikit-learn>=0.24.0",
        "matplotlib>=3.3.0",
        "tqdm>=4.50.0",
        "Pillow>=8.0.0",
        "scipy>=1.5.0",
    ],
    extras_require={
        "dev": [
            "jupyter>=1.0.0",
            "tensorboard>=2.5.0",
            "pytest>=6.0.0",
        ],
    },
    entry_points={
        "console_scripts": [],
    },
)
