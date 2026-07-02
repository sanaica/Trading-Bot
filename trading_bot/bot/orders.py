import uuid
from pybit.unified_trading import HTTP
from bot.logging_config import logger
from bot.validators import OrderSide, OrderType

def place_order(
    client: HTTP,
    symbol: str,
    side: OrderSide,
    order_type: OrderType,
    quantity: float,
    price: float = None,
    is_mock: bool = False
) -> dict:
    try:
        logger.info(f"{'MOCK ' if is_mock else ''}Placing {order_type.value} {side.value} order for {quantity} {symbol}...")
        
        if is_mock:
            # Mock successful response
            order_info = {
                "orderId": f"mock-{uuid.uuid4().hex[:8]}",
                "status": "Mock Created (Simulated)",
                "qty": quantity,
                "price": price if price else "Market Price"
            }
            logger.info(f"Mock Order successfully placed: {order_info}")
            return order_info

        # Real Bybit Execution below...
        params = {
            "category": "linear",  # linear for USDT Perpetuals
            "symbol": symbol,
            "side": side.value,
            "orderType": order_type.value,
            "qty": str(quantity), # Pybit often expects strings for numbers to avoid precision issues
        }

        if order_type == OrderType.LIMIT:
            params["price"] = str(price)
            params["timeInForce"] = "GTC"

        response = client.place_order(**params)
        
        if response.get("retCode") != 0:
            error_msg = response.get("retMsg", "Unknown error")
            logger.error(f"Bybit API Error: {error_msg}")
            raise Exception(f"API Error: {error_msg}")
            
        result_data = response.get("result", {})
        
        # Extracting relevant information
        order_info = {
            "orderId": result_data.get("orderId"),
            "status": "Created (See Bybit UI for fill status)",
            "qty": quantity,
            "price": price if price else "Market Price"
        }
        
        logger.info(f"Order successfully placed: {order_info}")
        return order_info

    except Exception as e:
        logger.error(f"Error while placing order: {e}")
        raise
