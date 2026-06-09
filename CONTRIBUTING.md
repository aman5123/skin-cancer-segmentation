# Contributing to Skin Cancer Segmentation Project

Thank you for your interest in contributing! Please follow the guidelines below.

## How to Contribute

### Reporting Bugs

- Use the issue tracker to report bugs
- Describe the bug clearly with steps to reproduce
- Include your environment (Python version, PyTorch version, OS)
- Attach error messages and logs

### Suggesting Enhancements

- Use the issue tracker for feature requests
- Clearly describe the enhancement and its benefits
- Provide use cases or examples

### Pull Requests

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/yourusername/skin-cancer-segmentation.git
   cd skin-cancer-segmentation
   ```

3. **Create a new branch** for your changes:
   ```bash
   git checkout -b feature/your-feature-name
   # or for bug fixes:
   git checkout -b bugfix/issue-description
   ```

4. **Make your changes** and test thoroughly

5. **Commit with clear messages**:
   ```bash
   git commit -m "Add feature: description of changes"
   ```

6. **Push to your branch**:
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request** on GitHub with:
   - Clear title and description
   - Reference to related issues (#issue_number)
   - Description of changes made
   - Testing performed

## Coding Standards

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions focused and modular
- Use type hints where appropriate

## Testing

Before submitting a PR:
- Test your changes with different input sizes
- Verify GPU/CPU compatibility
- Check memory usage
- Run on sample data from the dataset

## Documentation

- Update README.md if adding new features
- Add docstrings to new functions
- Update requirements.txt if adding dependencies
- Include examples in documentation

## Development Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Make your changes and test
jupyter notebook skin-segmentaion.ipynb
```

## Commit Message Guidelines

- Use clear, descriptive messages
- Start with a verb (Add, Fix, Update, etc.)
- Keep first line under 50 characters
- Use present tense

Examples:
- ✅ `Add data augmentation for rotation`
- ✅ `Fix GPU memory leak in training loop`
- ✅ `Update documentation for inference`
- ❌ `changes` (too vague)
- ❌ `Fixed bug in model` (past tense)

## Code Review Process

- All PRs will be reviewed by maintainers
- Provide constructive feedback
- Be respectful and helpful
- Address feedback promptly

## Questions?

- Check existing issues and documentation
- Create a new issue with the "question" label
- Include as much context as possible

## Code of Conduct

- Be respectful and inclusive
- Welcome diverse perspectives
- Focus on constructive feedback
- Report inappropriate behavior to maintainers

Thank you for contributing! 🎉
