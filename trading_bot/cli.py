import typer
from rich.console import Console
from rich.prompt import Confirm
from bot.client import get_bybit_client
from bot.orders import place_order
from bot.validators import validate_symbol, validate_quantity, validate_price, OrderSide, OrderType
from bot.logging_config import logger

app = typer.Typer(help="Simplified Trading Bot for Bybit Testnet (USDT Perpetuals).")
console = Console()

@app.command()
def trade(
    symbol: str = typer.Option(..., "--symbol", "-s", help="Trading pair symbol, e.g., BTCUSDT"),
    side: OrderSide = typer.Option(..., "--side", "-d", help="Order side: Buy or Sell", case_sensitive=False),
    order_type: OrderType = typer.Option(..., "--type", "-t", help="Order type: Market or Limit", case_sensitive=False),
    quantity: float = typer.Option(..., "--quantity", "-q", help="Quantity to trade"),
    price: float = typer.Option(None, "--price", "-p", help="Price for LIMIT orders"),
    mock: bool = typer.Option(False, "--mock", help="Run in mock mode without hitting the exchange")
):
    try:
        # Validations
        valid_symbol = validate_symbol(symbol)
        valid_qty = validate_quantity(quantity)
        valid_price = validate_price(order_type, price)

        # Try to fetch and plot recent price data
        try:
            import plotext as plt
            from pybit.unified_trading import HTTP
            
            console.print(f"\n[dim]Fetching recent market data for {valid_symbol}...[/dim]")
            temp_client = HTTP(testnet=True) # Public endpoint doesn't need API keys
            res = temp_client.get_kline(category="linear", symbol=valid_symbol, interval="15", limit=60)
            klines = res.get("result", {}).get("list", [])
            
            if klines:
                klines.reverse() # Bybit returns newest first, reverse for plotting
                prices = [float(k[4]) for k in klines] # Close prices
                
                plt.clf()
                plt.plotsize(80, 15)
                plt.theme("clear")
                plot_color = "green" if side.value == "Buy" else "red"
                plt.plot(prices, color=plot_color)
                plt.title(f"{valid_symbol} - Last 15 Hours Trend")
                plt.show()
                console.print()
        except Exception as e:
            logger.warning(f"Could not load market graph: {e}")

        # Print Order Summary
        console.print(f"\n[bold {'magenta' if mock else 'cyan'}]{'MOCK ' if mock else ''}Order Summary:[/bold {'magenta' if mock else 'cyan'}]")
        console.print(f"  [bold]Symbol:[/bold] {valid_symbol}")
        console.print(f"  [bold]Side:[/bold] {side.value}")
        console.print(f"  [bold]Type:[/bold] {order_type.value}")
        console.print(f"  [bold]Quantity:[/bold] {valid_qty}")
        if order_type == OrderType.LIMIT:
            console.print(f"  [bold]Price:[/bold] {valid_price}")
        if mock:
            console.print("  [bold magenta]Mode:[/bold magenta] MOCK (No API requests will be made)")
        console.print()

        # Interactive confirmation prompt
        confirm = Confirm.ask(f"Do you want to execute this {'MOCK ' if mock else ''}trade?")
        if not confirm:
            console.print(f"[yellow]{'Mock t' if mock else 'T'}rade cancelled by user.[/yellow]")
            logger.info(f"{'Mock t' if mock else 'T'}rade cancelled by user via CLI.")
            raise typer.Exit()

        console.print(f"\n[{'magenta' if mock else 'cyan'}]Initializing client and placing order...[/{'magenta' if mock else 'cyan'}]")
        
        client = None
        if not mock:
            client = get_bybit_client()
        
        result = place_order(
            client=client,
            symbol=valid_symbol,
            side=side,
            order_type=order_type,
            quantity=valid_qty,
            price=valid_price,
            is_mock=mock
        )

        console.print(f"\n[bold {'magenta' if mock else 'green'}]{'Mock ' if mock else ''}Trade Executed Successfully![/bold {'magenta' if mock else 'green'}]")
        console.print(f"  [{'magenta' if mock else 'green'}]Order ID:[/{'magenta' if mock else 'green'}] {result.get('orderId', 'N/A')}")
        console.print(f"  [{'magenta' if mock else 'green'}]Status:[/{'magenta' if mock else 'green'}] {result.get('status', 'N/A')}")
        console.print(f"  [{'magenta' if mock else 'green'}]Requested Qty:[/{'magenta' if mock else 'green'}] {result.get('qty', 'N/A')}")
        console.print(f"  [{'magenta' if mock else 'green'}]Price:[/{'magenta' if mock else 'green'}] {result.get('price', 'N/A')}")

    except ValueError as ve:
        console.print(f"\n[bold red]Validation Error:[/bold red] {ve}")
        logger.error(f"Validation Error: {ve}")
        raise typer.Exit(code=1)
    except Exception as e:
        console.print(f"\n[bold red]Execution Error:[/bold red] Check logs for details. ({e})")
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
