# Quick Start Guide

Get up and running with Cerevox MCP Server in 5 minutes!

## 1. Installation

```bash
# Install from source
git clone https://github.com/CerevoxAI/cerevox-mcp-server.git
cd cerevox-mcp-server
pip install -e .
```

## 2. Get Your API Key

1. Go to [cerevox.ai](https://cerevox.ai)
2. Sign up or log in
3. Navigate to API Keys
4. Create a new API key
5. Copy the key

## 3. Configure Environment

```bash
# Set your API key
export CEREVOX_API_KEY="your-api-key-here"

# Or add to your shell profile
echo 'export CEREVOX_API_KEY="your-api-key-here"' >> ~/.zshrc
source ~/.zshrc
```

## 4. Test the Server

```bash
# Run the server directly
python -m cerevox_mcp_server
```

You should see: `Starting Cerevox MCP Server...`

Press `Ctrl+C` to stop.

## 5. Connect to Claude Desktop

### macOS

1. Open: `~/Library/Application Support/Claude/claude_desktop_config.json`

2. Add this configuration:
```json
{
  "mcpServers": {
    "cerevox": {
      "command": "python",
      "args": ["-m", "cerevox_mcp_server"],
      "env": {
        "CEREVOX_API_KEY": "your-api-key-here"
      }
    }
  }
}
```

3. Restart Claude Desktop

### Windows

1. Open: `%APPDATA%\Claude\claude_desktop_config.json`

2. Add the same configuration as above

3. Restart Claude Desktop

## 6. Try It Out!

In Claude Desktop, try these commands:

### Parse a Document

```
Use the lexa_parse_document tool to parse this PDF:
https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf
```

### RAG Workflow

```
1. Create a hippo folder with ID "quickstart" and name "Quick Start Test"
2. Upload https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf to the "quickstart" folder
3. Create a chat session for the "quickstart" folder
4. Ask a question: "What is this document about?"
```

### Check Your Account

```
Get my account information and usage metrics
```

## Common First Steps

### Document Analysis

Perfect for extracting information from PDFs, contracts, reports:

```
Parse this document and extract key information:
https://example.com/your-document.pdf
```

### Build a Knowledge Base

Create a searchable document collection:

```
1. Create a folder called "company_docs"
2. Upload multiple documents
3. Create a chat and ask questions across all documents
```

### Monitor Usage

Track your API usage:

```
Show me my account plan and current usage
```

## Next Steps

- Read the [full README](README.md) for all available tools
- Check out [CONTRIBUTING.md](CONTRIBUTING.md) to contribute
- Join our [Discord](https://discord.gg/cerevox) for support
- Explore the [Cerevox documentation](https://docs.cerevox.ai)

## Troubleshooting

### "CEREVOX_API_KEY not set"

Make sure you've exported the environment variable:
```bash
export CEREVOX_API_KEY="your-key"
```

### "Connection refused"

Check that the server is running and your client is configured correctly.

### "Authentication failed"

Verify your API key is valid at https://cerevox.ai/account/keys

## Getting Help

- **Documentation**: https://docs.cerevox.ai
- **GitHub Issues**: https://github.com/CerevoxAI/cerevox-mcp-server/issues
- **Discord**: https://discord.gg/cerevox
- **Email**: support@cerevox.ai

---

Happy building with Cerevox! 🚀
