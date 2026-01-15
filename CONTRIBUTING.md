# Contributing to Project Drishti

Thank you for your interest in contributing to Project Drishti! This document provides guidelines for contributing to the project.

## Code of Conduct

This project follows a professional code of conduct. Please be respectful and constructive in all interactions.

## How to Contribute

### Reporting Issues

If you find a bug or have a suggestion:

1. Check if the issue already exists in the [Issues](https://github.com/yourusername/project-drishti/issues) tab
2. If not, create a new issue with:
   - Clear, descriptive title
   - Detailed description of the problem/suggestion
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Screenshots if applicable
   - Your environment details (OS, Python version, browser)

### Pull Requests

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/project-drishti.git
   cd project-drishti
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow the existing code style
   - Add comments for complex logic
   - Update documentation if needed

4. **Test your changes**
   ```bash
   # Run the analysis
   python analysis.py
   
   # Launch the dashboard
   streamlit run app.py
   
   # Verify all features work correctly
   ```

5. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add meaningful commit message"
   ```
   
   Commit message format:
   - `feat: Add new feature`
   - `fix: Fix bug in X`
   - `docs: Update documentation`
   - `style: Format code`
   - `refactor: Restructure code`
   - `test: Add tests`

6. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Open a Pull Request**
   - Go to the original repository
   - Click "New Pull Request"
   - Select your feature branch
   - Provide a clear description of your changes
   - Link any related issues

## Development Setup

### Prerequisites

- Python 3.8 or higher
- Git
- Text editor or IDE

### Local Setup

```bash
# Clone your fork
git clone https://github.com/YOUR-USERNAME/project-drishti.git
cd project-drishti

# Install dependencies
pip install -r requirements.txt

# Run the dashboard
streamlit run app.py
```

## Code Style Guidelines

### Python

- Follow PEP 8 style guide
- Use meaningful variable names
- Add docstrings to functions
- Keep functions focused and concise
- Use type hints where applicable

Example:
```python
def calculate_coverage(actual: int, expected: int) -> float:
    """
    Calculate coverage percentage.
    
    Args:
        actual: Number of actual updates
        expected: Number of expected updates
    
    Returns:
        Coverage percentage (0-100)
    """
    if expected == 0:
        return 0.0
    return min((actual / expected) * 100, 100.0)
```

### Documentation

- Update README.md for user-facing changes
- Update docstrings for code changes
- Add comments for complex algorithms
- Update CHANGELOG.md (if exists)

### Streamlit/UI

- Use consistent color palette
- Follow existing styling patterns
- Ensure responsive design
- Test on multiple screen sizes
- Add helpful tooltips and labels

## What to Contribute

### High Priority

- Bug fixes
- Performance improvements
- Documentation improvements
- Test coverage
- Accessibility enhancements

### Medium Priority

- New visualizations
- Additional filters
- Export features
- UI improvements

### Ideas Welcome

- Mobile optimizations
- Dark mode support
- Advanced analytics
- Data quality checks
- Internationalization

## Testing

Before submitting a PR:

- [ ] Dashboard loads without errors
- [ ] All filters work correctly
- [ ] Maps render properly
- [ ] Tables display and sort correctly
- [ ] Download features work
- [ ] Expandable sections function
- [ ] No console errors
- [ ] Responsive on mobile/tablet

## Documentation

When adding new features:

- Update README.md
- Add entry to docs/ if substantial
- Include inline code comments
- Update any affected documentation files

## Questions?

If you have questions:

1. Check the [Documentation](docs/)
2. Search existing [Issues](https://github.com/yourusername/project-drishti/issues)
3. Open a new issue with the `question` label

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing to Project Drishti!** 🙏
