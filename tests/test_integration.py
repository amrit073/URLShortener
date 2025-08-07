import pytest
import tempfile
import os
from unittest.mock import patch
from fastapi.testclient import TestClient
from main import app
from app.utils.database import init_db


class TestURLShortener:
    @pytest.fixture(autouse=True)
    def setup_test_db(self):
        # create a temporary database file
        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as tmp_db:
            test_db_path = tmp_db.name

        try:
            with patch("config.DB_PATH", test_db_path):
                init_db()
                yield test_db_path
        finally:
            # remove the temporary database file
            if os.path.exists(test_db_path):
                try:
                    os.unlink(test_db_path)
                except OSError:
                    pass

    @pytest.fixture
    def client(self, setup_test_db):
        with patch("config.DB_PATH", setup_test_db):
            return TestClient(app)

    def test_shorten_url_success(self, client):
        response = client.post(
            "/shorten", json={"url": "https://example.com/very/long/url"}
        )

        assert response.status_code == 200
        data = response.json()
        assert "short_url" in data
        assert data["short_url"].startswith("http://localhost:8000/")

    def test_redirect_url_success(self, client):
        # create a short URL
        shorten_response = client.post(
            "/shorten", json={"url": "https://example.com/original/url"}
        )
        assert shorten_response.status_code == 200

        short_url_data = shorten_response.json()
        short_code = short_url_data["short_url"].split("/")[-1]

        # redirect using the short code
        redirect_response = client.get(f"/{short_code}", follow_redirects=False)
        assert redirect_response.status_code == 307
        assert (
            redirect_response.headers["location"] == "https://example.com/original/url"
        )

    def test_redirect_url_not_found(self, client):
        """Test redirection with non-existent short code."""
        response = client.get("/nonexistent")
        assert response.status_code == 404
        data = response.json()
        assert data["detail"] == "Invalid short URL"
