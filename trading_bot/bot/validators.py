from enum import Enum
from typing import Optional

class OrderSide(str, Enum):
    BUY = "Buy"
    SELL = "Sell"

class OrderType(str, Enum):
    MARKET = "Market"
    LIMIT = "Limit"

def validate_symbol(symbol: str) -> str:
    if not symbol or not symbol.isalnum():
        raise ValueError("Invalid symbol format. It should be alphanumeric (e.g., BTCUSDT).")
    return symbol.upper()

def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError("Quantity must be a positive number.")
    return quantity

def validate_price(order_type: OrderType, price: Optional[float]) -> Optional[float]:
    if order_type == OrderType.LIMIT:
        if price is None or price <= 0:
            raise ValueError("A positive price must be provided for LIMIT orders.")
    return price
