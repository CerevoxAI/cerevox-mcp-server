"""
Pytest configuration and shared fixtures for Cerevox MCP Server tests.

This file contains common fixtures used across multiple test files.
"""

import pytest
from unittest.mock import AsyncMock, MagicMock


@pytest.fixture
def mock_api_key(monkeypatch):
    """Fixture to set a mock API key in environment."""
    monkeypatch.setenv("CEREVOX_API_KEY", "test-api-key-12345")
    return "test-api-key-12345"


@pytest.fixture
def mock_lexa_client():
    """Fixture providing a mocked AsyncLexa client."""
    mock_client = AsyncMock()
    mock_client.parse_urls = AsyncMock()
    mock_client._get_job_status = MagicMock()
    return mock_client


@pytest.fixture
def mock_hippo_client():
    """Fixture providing a mocked AsyncHippo client."""
    mock_client = AsyncMock()

    # Folder methods
    mock_client.create_folder = AsyncMock()
    mock_client.get_folders = AsyncMock()
    mock_client.get_folder_by_id = AsyncMock()
    mock_client.delete_folder = AsyncMock()

    # File methods
    mock_client.upload_file_from_url = AsyncMock()
    mock_client.get_files = AsyncMock()
    mock_client.get_file_by_id = AsyncMock()
    mock_client.delete_file_by_id = AsyncMock()

    # Chat methods
    mock_client.create_chat = AsyncMock()
    mock_client.get_chats = AsyncMock()
    mock_client.submit_ask = AsyncMock()
    mock_client.get_asks = AsyncMock()
    mock_client.get_ask_by_index = AsyncMock()
    mock_client.delete_chat = AsyncMock()

    return mock_client


@pytest.fixture
def mock_account_client():
    """Fixture providing a mocked Account client."""
    mock_client = MagicMock()
    mock_client.get_account_info = MagicMock()
    mock_client.get_account_usage = MagicMock()
    mock_client.get_account_plan = MagicMock()
    mock_client.get_users = MagicMock()
    mock_client.get_user_me = MagicMock()
    return mock_client


@pytest.fixture
def sample_document_response():
    """Fixture providing sample document parsing response."""
    from cerevox.utils import Document

    mock_doc = MagicMock(spec=Document)
    mock_doc.filename = "test_document.pdf"
    mock_doc.content = "This is sample document content." * 20
    mock_doc.pages = [MagicMock() for _ in range(5)]
    mock_doc.tables = [MagicMock() for _ in range(2)]

    return [mock_doc]


@pytest.fixture
def sample_folder_response():
    """Fixture providing sample folder response."""
    mock_folder = MagicMock()
    mock_folder.folder_id = "test_folder"
    mock_folder.folder_name = "Test Folder"
    mock_folder.created_at = "2024-01-01T00:00:00Z"
    mock_folder.status = "ready"
    return mock_folder


@pytest.fixture
def sample_file_response():
    """Fixture providing sample file response."""
    mock_file = MagicMock()
    mock_file.file_id = "test_file_123"
    mock_file.filename = "document.pdf"
    mock_file.status = "ready"
    mock_file.uploaded_at = "2024-01-01T00:00:00Z"
    return mock_file


@pytest.fixture
def sample_chat_response():
    """Fixture providing sample chat response."""
    mock_chat = MagicMock()
    mock_chat.chat_id = "chat_123"
    mock_chat.folder_id = "test_folder"
    mock_chat.created_at = "2024-01-01T00:00:00Z"
    return mock_chat


@pytest.fixture
def sample_ask_response():
    """Fixture providing sample Q&A response."""
    mock_response = MagicMock()
    mock_response.response = "This is the AI-generated answer to your question."
    mock_response.sources = [
        MagicMock(filename="doc1.pdf", content="Relevant passage 1"),
        MagicMock(filename="doc2.pdf", content="Relevant passage 2"),
    ]
    return mock_response


@pytest.fixture
def sample_account_info():
    """Fixture providing sample account info."""
    mock_account = MagicMock()
    mock_account.account_id = "account_123"
    mock_account.account_name = "Test Account"
    mock_account.created_at = "2024-01-01T00:00:00Z"
    return mock_account


@pytest.fixture
def sample_usage_metrics():
    """Fixture providing sample usage metrics."""
    mock_usage = MagicMock()
    mock_usage.api_calls = 1000
    mock_usage.pages_processed = 5000
    return mock_usage
