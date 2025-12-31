# Contributing

We welcome contributions from everyone, especially first-time contributors! This guide will help you get started.

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork locally**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/repository.git
   cd repository
   ```
3. **Create a new branch** for your feature:
   ```bash
   git checkout -b feature/your-feature-name
   ```
4. **Install development dependencies**:
   ```bash
   pip install -r requirements.txt
   pytest  # Verify setup by running tests
   ```

## Making Changes

- Keep changes small and focused
- Add comments explaining your code (especially helpful for beginners reading later!)
- Update tests if you modify existing functionality

## Before Submitting

**Please make sure all tests pass**:

```bash
python -m pytest tests/
```

If tests fail, check the output carefully or ask for help in an issue.

## Tips for First-Time Contributors

- Start with issues labeled `good first issue`
- Don't hesitate to ask questions - we're here to help!
- Small contributions (documentation, comments, tests) are valuable

Thank you for contributing! 🎉
