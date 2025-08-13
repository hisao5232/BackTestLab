from django.shortcuts import render
from .forms import ScreeningForm
import yfinance as yf

def screening_view(request):
    result = None

    if request.method == 'POST':
        form = ScreeningForm(request.POST)
        if form.is_valid():
            min_price = form.cleaned_data['min_price']

            # 例: テスト用に固定の銘柄リスト
            tickers = ['AAPL', 'MSFT', 'GOOGL', 'TSLA', 'AMZN']
            result = []

            for ticker in tickers:
                data = yf.Ticker(ticker)
                hist = data.history(period="1d")  # 最新1日分
                if not hist.empty:
                    close_price = hist['Close'].iloc[-1]
                    if close_price >= min_price:
                        result.append({
                            'ticker': ticker,
                            'price': round(close_price, 2)
                        })

    else:
        form = ScreeningForm()

    return render(request, 'screener/screening.html', {
        'form': form,
        'result': result
    })
