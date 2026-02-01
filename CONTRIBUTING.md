# Contributing to Jarvis

Thank you for your interest in contributing to Jarvis! This document provides guidelines and instructions for contributing.

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in Issues
2. Create a new issue with:
   - Clear, descriptive title
   - Steps to reproduce
   - Expected vs actual behavior
   - System information (OS, Python version)
   - Error messages/logs

### Suggesting Features

1. Open an issue with the "enhancement" label
2. Describe the feature and its use case
3. Explain how it would work
4. Consider implementation complexity

### Code Contributions

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes
4. Test thoroughly
5. Commit with clear messages
6. Push to your fork
7. Create a Pull Request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/your-username/jarvis.git
cd jarvis

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Add your API keys

# Test installation
python test_installation.py
```

## Code Style

- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Add docstrings to classes and functions
- Keep functions focused and small
- Comment complex logic

### Example

```python
class MyCommand(Command):
    """
    Handles my specific command functionality.
    
    This command does X when the user says Y.
    """
    
    def can_handle(self, text):
        """Check if this command can handle the given text."""
        return "trigger phrase" in text.lower()
    
    def execute(self, text, jarvis):
        """
        Execute the command.
        
        Args:
            text: The user's input text
            jarvis: The Jarvis instance
            
        Returns:
            str: Response to speak to the user
        """
        # Implementation
        return "Response"
```

## Adding New Commands

1. Create a new command class in appropriate file:
   - System operations → `commands/system_commands.py`
   - Vision features → `commands/vision_commands.py`
   - General purpose → `commands/general_commands.py`
   - Or create new file for new category

2. Inherit from `Command` base class

3. Implement required methods:
   - `can_handle(text)` - Return True if command applies
   - `execute(text, jarvis)` - Perform the command
   - `get_priority()` - Optional, return priority (default 0)

4. Register in `jarvis.py`:
   ```python
   from commands.your_module import YourCommand
   self.register_command(YourCommand())
   ```

5. Add tests if possible

6. Update documentation

## Adding Core Features

1. Create module in `core/` directory
2. Follow existing module patterns
3. Initialize in `Jarvis.__init__()`
4. Update `config.py` if needed
5. Document in ARCHITECTURE.md

## Testing

Before submitting:

```bash
# Test installation
python test_installation.py

# Test basic functionality
python jarvis.py

# Try various commands
# Test error cases
```

## Documentation

Update documentation when:
- Adding new features
- Changing behavior
- Adding dependencies
- Modifying configuration

Files to update:
- `README.md` - User-facing documentation
- `ARCHITECTURE.md` - Technical details
- `QUICK_START.md` - Getting started guide
- Code comments and docstrings

## Commit Messages

Use clear, descriptive commit messages:

```
Add voice cloning feature

- Implement voice profile recording
- Add voice synthesis with custom profile
- Update documentation
- Add example usage
```

Format:
- First line: Brief summary (50 chars or less)
- Blank line
- Detailed description if needed
- List changes with bullet points

## Pull Request Process

1. Update README.md with details of changes
2. Update ARCHITECTURE.md if architecture changed
3. Test on your system
4. Create PR with:
   - Clear description of changes
   - Reference to related issues
   - Screenshots/demos if applicable

5. Address review comments
6. Maintain PR until merged

## Code Review

All submissions require review. Reviewers will check:
- Code quality and style
- Functionality and correctness
- Test coverage
- Documentation
- Security implications
- Performance impact

## Community Guidelines

- Be respectful and inclusive
- Welcome newcomers
- Provide constructive feedback
- Focus on the code, not the person
- Help others learn and grow

## Questions?

- Open an issue with the "question" label
- Check existing documentation
- Review closed issues for answers

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

Thank you for contributing to Jarvis! 🚀
