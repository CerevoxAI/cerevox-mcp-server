# Contributing to Cerevox MCP Server

Thank you for your interest in contributing to the Cerevox MCP Server! We welcome contributions from the community.

## Getting Started

### Prerequisites

- Python 3.9 or higher
- Git
- A Cerevox API key for testing

### Development Setup

1. **Fork and clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/cerevox-mcp-server.git
cd cerevox-mcp-server
```

2. **Create a virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install in development mode**

```bash
pip install -e ".[dev]"
```

4. **Set up your API key**

```bash
export CEREVOX_API_KEY="your-test-api-key"
```

## Development Workflow

### Making Changes

1. **Create a new branch**

```bash
git checkout -b feature/your-feature-name
```

2. **Make your changes**

- Write clear, well-documented code
- Follow the existing code style
- Add tests for new functionality
- Update documentation as needed

3. **Format your code**

```bash
black src/
```

4. **Run type checking**

```bash
mypy src/
```

5. **Run tests**

```bash
pytest
```

### Commit Guidelines

- Write clear, concise commit messages
- Use present tense ("Add feature" not "Added feature")
- Reference issues and pull requests when relevant
- Keep commits focused on a single change

Example:
```
Add hippo_search_files tool

- Implement file search across folders
- Add tests for search functionality
- Update README with search examples

Closes #42
```

### Submitting Changes

1. **Push your changes**

```bash
git push origin feature/your-feature-name
```

2. **Create a Pull Request**

- Go to the repository on GitHub
- Click "New Pull Request"
- Select your branch
- Fill out the PR template
- Link any related issues

3. **Code Review**

- Address any feedback from reviewers
- Make requested changes
- Push updates to your branch

## Code Style

### Python Style

We follow PEP 8 with these specifics:
- Line length: 88 characters (Black default)
- Use type hints for all functions
- Write docstrings for all public APIs
- Use f-strings for string formatting

### Documentation

- Update README.md for user-facing changes
- Add docstrings to all new functions and classes
- Include examples in docstrings where helpful
- Update CHANGELOG.md for notable changes

### Testing

- Write tests for all new functionality
- Maintain or improve code coverage
- Use pytest fixtures for common setup
- Mock external API calls in tests

## Adding New Tools

When adding a new MCP tool:

1. **Define the tool** in `list_tools()`:
```python
Tool(
    name="your_tool_name",
    description="Clear description of what the tool does",
    inputSchema={
        "type": "object",
        "properties": {
            "param": {
                "type": "string",
                "description": "Parameter description"
            }
        },
        "required": ["param"]
    }
)
```

2. **Implement the handler**:
```python
async def handle_your_tool_name(arguments: dict[str, Any]) -> list[TextContent]:
    """Handle your tool execution."""
    # Validate inputs
    # Call Cerevox API
    # Format response
    # Return TextContent
```

3. **Add to call_tool()** router:
```python
elif name == "your_tool_name":
    return await handle_your_tool_name(arguments)
```

4. **Write tests**:
```python
@pytest.mark.asyncio
async def test_your_tool_name():
    # Test implementation
    pass
```

5. **Update documentation**:
- Add to README.md tool list
- Add usage examples
- Update changelog

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_tools.py

# Run with coverage
pytest --cov=cerevox_mcp_server

# Run specific test
pytest tests/test_tools.py::test_lexa_parse_document
```

### Writing Tests

- Use `pytest` fixtures for setup
- Mock external API calls
- Test both success and error cases
- Use descriptive test names

Example:
```python
import pytest
from unittest.mock import AsyncMock, patch

@pytest.mark.asyncio
async def test_hippo_create_folder_success():
    with patch('cerevox_mcp_server.get_hippo_client') as mock_client:
        mock_client.return_value.create_folder = AsyncMock()
        # Test implementation
```

## Documentation

### Updating README

When adding features:
- Add to appropriate section
- Include usage examples
- Update tool tables
- Keep examples concise

### API Documentation

- Use Google-style docstrings
- Include parameter types
- Document return values
- Add usage examples

Example:
```python
async def handle_tool(arguments: dict[str, Any]) -> list[TextContent]:
    """
    Handle tool execution with validation.

    Args:
        arguments: Dictionary of tool arguments

    Returns:
        List of TextContent responses

    Raises:
        ValueError: If required arguments are missing

    Example:
        >>> result = await handle_tool({"param": "value"})
    """
```

## Issue Guidelines

### Reporting Bugs

Include:
- Clear description of the bug
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python version)
- Relevant logs or error messages

### Requesting Features

Include:
- Use case for the feature
- Proposed API or usage
- Why this benefits users
- Alternative approaches considered

### Asking Questions

- Check existing issues first
- Use GitHub Discussions for general questions
- Join our Discord for real-time help
- Email support@cerevox.ai for account issues

## Code of Conduct

### Our Standards

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Assume good intentions

### Enforcement

Unacceptable behavior can be reported to support@cerevox.ai. All complaints will be reviewed and investigated.

## Release Process

Maintainers handle releases:

1. Update version in `pyproject.toml`
2. Update CHANGELOG.md
3. Create git tag
4. Build and publish to PyPI
5. Create GitHub release

## Questions?

- **GitHub Discussions**: For general questions
- **Discord**: https://discord.gg/cerevox
- **Email**: support@cerevox.ai

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Cerevox MCP Server! 🎉
