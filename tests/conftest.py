"""共用 fixtures
外部服務使用Mock替代，避免影響測試。
"""

import pytest

from domain.order import ProductNotFoundError, ProductReference, ProductUnavailableError
from infrastructure.order_repository import OrderRepository


class MockProductClient:
    """假商品服務：外部 ms-product 的替身。"""

    def __init__(self, fail: bool = False) -> None:
        self._products = {
            "p-1": ProductReference("p-1", "機械式鍵盤", 350),
            "p-2": ProductReference("p-2", "無線滑鼠", 129),
        }
        self.calls: list[str] = []
        self._fail = fail

    async def get_product(self, product_id: str) -> ProductReference:
        self.calls.append(product_id)
        if self._fail:
            raise ProductUnavailableError("connection refused")
        if product_id not in self._products:
            raise ProductNotFoundError(product_id)
        return self._products[product_id]


@pytest.fixture
def mock_product_client() -> type[MockProductClient]:
    """建立假商品服務。"""
    return MockProductClient


@pytest.fixture
def order_repository(tmp_path) -> OrderRepository:
    """測試用的訂單存儲。"""
    return OrderRepository(str(tmp_path / "orders.db"))
