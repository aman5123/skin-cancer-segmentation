---
name: Bug Report
about: Report a bug or issue with the code
title: "[BUG] "
labels: bug
assignees: ''

---

## Describe the Bug
A clear and concise description of what the bug is.

## Steps to Reproduce
Steps to reproduce the behavior:
1. ...
2. ...
3. ...

## Expected Behavior
What you expected to happen.

## Actual Behavior
What actually happened.

## Error Messages / Logs
If applicable, paste the error message or relevant logs:
```
Error message here
```

## Environment
Please complete the following information:
- **OS**: [e.g., Windows 10, Ubuntu 20.04, macOS]
- **Python Version**: [e.g., 3.8, 3.9, 3.10]
- **PyTorch Version**: [e.g., 1.9, 1.13]
- **CUDA Version** (if applicable): [e.g., 11.8]
- **GPU** (if used): [e.g., RTX 3080, CPU only]

## System Information
Run this and paste output:
```bash
python -c "import torch; print(torch.__version__); print(torch.cuda.is_available())"
```

## Additional Context
Add any other context about the problem here (e.g., dataset being used, modifications made to code, etc.).

## Screenshots
If applicable, add screenshots to help explain your problem.

## Checklist
- [ ] I have checked existing issues and this is not a duplicate
- [ ] I have followed the installation instructions in INSTALL.md
- [ ] I have updated config.py with correct paths
- [ ] I can reproduce the issue consistently
