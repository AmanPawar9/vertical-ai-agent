# Contributing to Vertical AI Agent

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork:** `git clone <your-fork-url>`
3. **Create a branch:** `git checkout -b feature/your-feature-name`
4. **Set up development environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   pip install pytest black flake8
   ```

## Development Guidelines

### Code Style
- Follow PEP 8 standards
- Use type hints for function parameters and returns
- Keep functions focused and small
- Maximum line length: 100 characters
- Use docstrings for all public functions

**Format your code:**
```bash
black src/ ui/
flake8 src/ ui/
```

### Testing
- Write tests for new features
- Run tests before submitting PR: `pytest`
- Aim for >80% code coverage

### Commit Messages
Use clear, descriptive commit messages:
```
Format: [TYPE] Brief description

Types:
- feat: New feature
- fix: Bug fix
- docs: Documentation
- refactor: Code refactoring
- test: Test additions
- chore: Build/config changes

Example:
feat: Add support for PDF compression during ingestion
docs: Update API endpoint examples in README
```

## Pull Request Process

1. **Update the README.md** if your changes affect functionality
2. **Update requirements.txt** if adding dependencies
3. **Test thoroughly:**
   - Run locally with sample data
   - Check API endpoints with `/docs`
   - Test Streamlit UI
   - Verify error handling

4. **Create a Pull Request** with:
   - Clear title describing the change
   - Description of what changed and why
   - Reference any related issues (#123)
   - Screenshots if UI-related

## Areas for Contribution

### High Priority
- [ ] Add unit tests for all modules
- [ ] Implement advanced caching for vector store
- [ ] Add conversation history persistence
- [ ] Implement role-based access control
- [ ] Add support for multiple file formats (DOCX, TXT)

### Medium Priority
- [ ] Improve error messages and logging
- [ ] Add telemetry and analytics
- [ ] Create admin dashboard
- [ ] Implement inventory update via API
- [ ] Add support for multiple language queries

### Nice to Have
- [ ] Dark mode for Streamlit UI
- [ ] Advanced search filters
- [ ] Export conversation to PDF
- [ ] Integration with other inventory systems
- [ ] Mobile app support

## Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_agent.py

# With coverage
pytest --cov=src --cov-report=html

# Watch mode
pytest-watch
```

## Documentation

- Keep README.md up-to-date
- Add docstrings to new functions
- Comment complex logic
- Update CHANGELOG.md with new features

## Security

- Never commit `.env` files
- Validate all user inputs
- Use parameterized queries (already implemented)
- Report security issues privately, not in public issues

## Performance Optimization

- Profile code before optimizing: `python -m cProfile`
- Monitor vector store size and search times
- Test with larger PDFs (10MB+)
- Check database query performance

## Deployment & Production

- Test with Docker: `docker build -t test . && docker run -p 8000:8000 -p 8501:8501 test`
- Verify all environment variables work
- Test with actual OpenAI API keys
- Check logs for errors

## Reporting Issues

When reporting bugs, include:
- Clear description of the issue
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment (OS, Python version, etc.)
- Relevant logs or error messages

## Questions?

Feel free to:
- Open a GitHub Discussion
- Create an issue with the `question` label
- Check existing documentation and issues

Thank you for contributing to Vertical AI Agent! 🚀
