"""Kiểm thử các endpoint nền tảng: health, chuẩn phản hồi lỗi và bảo vệ quyền admin."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    """GET /api/v1/health phải trả về 200 và đúng định dạng chuẩn."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    assert "message" in body
    assert body["data"]["status"] == "ok"


def test_not_found_format() -> None:
    """Endpoint không tồn tại phải trả về 404 theo chuẩn {success, message, data}."""
    response = client.get("/api/v1/duong-dan-khong-ton-tai")
    assert response.status_code == 404
    body = response.json()
    assert body["success"] is False
    assert "message" in body


def test_admin_route_requires_auth() -> None:
    """Router trong admin/ không có token phải trả về 401."""
    response = client.get("/api/v1/quan-tri/thong-ke/tong-quan")
    assert response.status_code == 401
    body = response.json()
    assert body["success"] is False


def test_stub_endpoint_returns_501() -> None:
    """Endpoint chưa triển khai nghiệp vụ phải trả về mã 501."""
    response = client.get("/api/v1/san-pham")
    assert response.status_code == 501
    body = response.json()
    assert body["success"] is False
