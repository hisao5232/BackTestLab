from django.shortcuts import render
from screener.forms import ScreeningForm
import yfinance as yf
from django.shortcuts import render

def screening_view(request):
    result = None
    if request.method == 'POST':
        form = ScreeningForm(request.POST)
        if form.is_valid():
            ticker = form.cleaned_data['ticker']
            start = form.cleaned_data['start_date']
            end = form.cleaned_data['end_date']
            data = yf.download(ticker, start=start, end=end)
            # ここで簡単に移動平均線を計算（例：20日移動平均）
            data['MA20'] = data['Close'].rolling(window=20).mean()
            # 表示用に最新のデータを辞書に変換
            result = data.tail(10).to_dict(orient='records')
    else:
        form = ScreeningForm()
    return render(request, 'screener/screening.html', {'form': form, 'result': result})

def home(request):
    return render(request, 'home.html')