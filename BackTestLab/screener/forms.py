from django import forms

class ScreeningForm(forms.Form):
    ticker = forms.CharField(label='銘柄コード', max_length=10)
    start_date = forms.DateField(label='開始日', widget=forms.DateInput(attrs={'type': 'date'}))
    end_date = forms.DateField(label='終了日', widget=forms.DateInput(attrs={'type': 'date'}))
    min_price = forms.FloatField(label='最低株価', required=True)