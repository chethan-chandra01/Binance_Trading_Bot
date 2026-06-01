import sys
import click

from bot.client import get_binance_client
from bot.orders import place_futures_order
from bot.validators import validate_order_inputs

@click.command()
@click.option('--symbol', required=True, help='Trading pair symbol (e.g., BTCUSDT).')
@click.option('--side', required=True, help='Order execution side: BUY or SELL.')
@click.option('--type', 'order_type', required=True, help='Order structural type: MARKET or LIMIT.')
@click.option('--quantity', required=True, help='Asset target size/quantity to trade.')
@click.option('--price', help='Target trigger price (Mandatory strictly for LIMIT orders).')
def main(symbol, side, order_type, quantity, price):
    """
    Simplified Crypto Trading Bot for Binance Futures Testnet (USDT-M).
    """
    click.echo(click.style("\n=== 🤖 Trading Bot Input Summary ===", fg="cyan", bold=True))
    click.echo(f"🔹 Symbol:   {symbol.upper()}")
    click.echo(f"🔹 Side:     {side.upper()}")
    click.echo(f"🔹 Type:     {order_type.upper()}")
    click.echo(f"🔹 Quantity: {quantity}")
    if price:
        click.echo(f"🔹 Price:    {price}")
    click.echo("===================================\n")

    # 1. Trigger Local Input Validation Engine
    is_valid, error_message = validate_order_inputs(symbol, side, order_type, quantity, price)
    if not is_valid:
        click.echo(click.style(f"❌ {error_message}", fg="red", bold=True), err=True)
        sys.exit(1)

    # 2. Establish Secure Connection to Binance Futures Testnet
    click.echo("🔄 Authenticating and connecting to Binance Testnet...")
    try:
        client = get_binance_client()
    except Exception as e:
        click.echo(click.style(f"❌ Connection Blocked: {str(e)}", fg="red", bold=True), err=True)
        sys.exit(1)

    # 3. Transmit and Place the Order
    click.echo("🚀 Submitting order payload to the exchange matching engine...")
    result = place_futures_order(client, symbol, side, order_type, quantity, price)

    # 4. Handle and Format the Response Back to the Terminal
    if result["success"]:
        data = result["data"]
        click.echo(click.style("\n✅ ORDER PLACED SUCCESSFULLY!", fg="green", bold=True))
        click.echo(click.style("-----------------------------------", fg="green"))
        click.echo(f"🆔 Order ID:       {data.get('orderId')}")
        click.echo(f"📊 Status:         {data.get('status')}")
        click.echo(f"📦 Executed Qty:   {data.get('executedQty')}")
        
        # Determine average execution price if directly returned, fallback to base price
        avg_price = data.get('avgPrice') if float(data.get('avgPrice', 0)) > 0 else data.get('price')
        click.echo(f"💰 Avg Exec Price: {avg_price}")
        click.echo(click.style("-----------------------------------", fg="green"))
        click.echo(click.style("📝 Details saved to 'bot.log'.\n", fg="white",dim=True))
    else:
        click.echo(click.style("\n❌ EXCHAGE ORDER FAILURE!", fg="red", bold=True))
        click.echo(click.style("-----------------------------------", fg="red"))
        click.echo(f"⚠️ Error Details: {result['error']}")
        click.echo(click.style("-----------------------------------\n", fg="red"))
        sys.exit(1)

if __name__ == '__main__':
    main()