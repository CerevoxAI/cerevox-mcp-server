# Changelog

All notable changes to the Cerevox MCP Server will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial MCP server implementation
- Lexa document parsing tools
  - `lexa_parse_document` - Parse documents from URLs
  - `lexa_get_job_status` - Monitor parsing jobs
- Hippo RAG and search tools
  - Folder management (create, list, get, delete)
  - File management (upload from URL, list, get, delete)
  - Chat sessions (create, list, delete)
  - Q&A with `hippo_ask_question`
  - Conversation history retrieval
- Account management tools
  - Account information and usage metrics
  - Plan details
  - User listing and current user info
- Comprehensive documentation
  - README with setup and usage examples
  - CONTRIBUTING guide
  - Example Claude Desktop configuration
- Development tooling
  - Type hints throughout
  - Black code formatting
  - Pytest test structure
  - MyPy type checking

### Security
- API key authentication via environment variable
- Secure credential handling

## [0.1.0] - TBD

### Added
- Initial release

[Unreleased]: https://github.com/CerevoxAI/cerevox-mcp-server/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/CerevoxAI/cerevox-mcp-server/releases/tag/v0.1.0
