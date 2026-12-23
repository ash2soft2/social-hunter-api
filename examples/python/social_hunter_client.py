"""Official lightweight Python client for the Social Hunter REST API v1.

Docs & API Keys: https://socialhunterlab.com/en/api-keys
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Dict, Optional

import requests


class SocialHunterError(RuntimeError):
    """Raised when the Social Hunter API returns a non-2xx or error payload."""

    def __init__(self, message: str, status_code: int = 0, payload: Optional[Dict[str, Any]] = None):
        super().__init__(message)
        self.status_code = status_code
        self.payload = payload or {}


class SocialHunterClient:
    """Thin synchronous client for https://socialhunterlab.com/api/v1/..."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: str = "https://socialhunterlab.com",
        timeout: int = 120,
    ) -> None:
        self.api_key = (api_key or os.getenv("SH_API_KEY", "")).strip()
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "SocialHunterPythonClient/1.0"})

    def _auth_headers(self) -> Dict[str, str]:
        if not self.api_key:
            raise SocialHunterError("Missing API key. Pass api_key=... or set SH_API_KEY env var.")
        return {"Authorization": f"Bearer {self.api_key}"}

    def get_schema(self, network: str, feature: str, lang: str = "en") -> Dict[str, Any]:
        """Public endpoint (no API key required): inspect fields & sample JSON."""
        url = f"{self.base_url}/api/v1/schema/{network}/{feature}"
        resp = self.session.get(url, params={"lang": lang}, timeout=30)
        data = resp.json()
        if not resp.ok or not data.get("ok"):
            raise SocialHunterError(data.get("error", f"HTTP {resp.status_code}"), resp.status_code, data)
        return data

    def get_account(self) -> Dict[str, Any]:
        """Return current USD balance, API key stats, and active catalog."""
        url = f"{self.base_url}/api/v1/account"
        resp = self.session.get(url, headers=self._auth_headers(), timeout=30)
        data = resp.json()
        if not resp.ok or not data.get("ok"):
            raise SocialHunterError(data.get("error", f"HTTP {resp.status_code}"), resp.status_code, data)
        return data

    def get_catalog(self, network: Optional[str] = None, lang: str = "en") -> Dict[str, Any]:
        """List all 142 active endpoints (optionally filtered by network)."""
        url = f"{self.base_url}/api/v1/catalog"
        params: Dict[str, str] = {"lang": lang}
        if network:
            params["network"] = network
        resp = self.session.get(url, headers=self._auth_headers(), params=params, timeout=30)
        data = resp.json()
        if not resp.ok or not data.get("ok"):
            raise SocialHunterError(data.get("error", f"HTTP {resp.status_code}"), resp.status_code, data)
        return data

    def extract(
        self,
        network: str,
        feature: str,
        params: Dict[str, Any],
        page: int = 1,
        per_page: int = 100,
    ) -> Dict[str, Any]:
        """Run a synchronous extraction and return structured JSON rows."""
        url = f"{self.base_url}/api/v1/extract/{network}/{feature}"
        payload = {**params, "format": "json", "sync": True, "page": page, "per_page": per_page}
        resp = self.session.post(url, headers=self._auth_headers(), json=payload, timeout=self.timeout)
        data = resp.json()
        if not resp.ok or not data.get("ok"):
            raise SocialHunterError(data.get("error", f"HTTP {resp.status_code}"), resp.status_code, data)
        return data

    def export_file(
        self,
        network: str,
        feature: str,
        params: Dict[str, Any],
        output_path: str | Path,
        fmt: str = "xlsx",
    ) -> Path:
        """Run an extraction and save directly as native Excel (.xlsx) or UTF-8 CSV."""
        if fmt not in ("xlsx", "csv"):
            raise ValueError("fmt must be 'xlsx' or 'csv'")
        url = f"{self.base_url}/api/v1/extract/{network}/{feature}"
        payload = {**params, "format": fmt, "sync": True}
        resp = self.session.post(url, headers=self._auth_headers(), json=payload, timeout=self.timeout)
        if not resp.ok:
            try:
                err = resp.json()
            except Exception:
                err = {"error": resp.text[:300]}
            raise SocialHunterError(err.get("error", f"HTTP {resp.status_code}"), resp.status_code, err)
        dest = Path(output_path)
        dest.write_bytes(resp.content)
        return dest
