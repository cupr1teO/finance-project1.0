# Простой анализатор акций
# Автор: Галочкин cupr1te Марк

import yfinance as yf
import matplotlib.pyplot as plt
import streamlit as lit

# Запрос тикера
print("Анализатор акций")
ticker = input("Введите тикер акции (например, AAPL): ")

# Загрузка данных
stock = yf.Ticker(ticker)
info = stock.info
data = stock.history(period="1y")

# Выводим основную информацию
print(f"\nИнформация о {ticker.upper()}")
print(f"Компания: {info['longName']}")
print(f"Текущая цена: ${info['currentPrice']}")
print(f"Сектор: {info['sector']}")
print(f"Страна: {info['country']}")
print(f"Капитализация: ${info['marketCap']}")
print(f"\nОсновные мультипликаторы")

# P/E
pe_ratio = info.get('trailingPE', 'Нет данных')
if pe_ratio != 'Нет данных':
    print(f"P/E (цена/прибыль): {pe_ratio:.2f}")
else:
    print(f"P/E (цена/прибыль): {pe_ratio}")

# P/B
pb_ratio = info.get('priceToBook', 'Нет данных')
if pb_ratio != 'Нет данных':
    print(f"P/B (цена/балансовая стоимость): {pb_ratio:.2f}")
else:
    print(f"P/B (цена/балансовая стоимость): {pb_ratio}")

# Дивидендная доходность
dividend_yield = info.get('dividendYield', 'Нет данных')
if dividend_yield != 'Нет данных' and dividend_yield is not None:
    print(f"Дивидендная доходность: {dividend_yield * 100:.2f}%")
else:
    print(f"Дивидендная доходность: Нет данных")

# P/S
ps_ratio = info.get('priceToSalesTrailing12Months', 'Нет данных')
if ps_ratio != 'Нет данных':
    print(f"P/S (цена/выручка): {ps_ratio:.2f}")
else:
    print(f"P/S (цена/выручка): {ps_ratio}")

# EV/EBITDA
ev_ebitda = info.get('enterpriseToEbitda', 'Нет данных')
if ev_ebitda != 'Нет данных':
    print(f"EV/EBITDA: {ev_ebitda:.2f}")
else:
    print(f"EV/EBITDA: {ev_ebitda}")

print(f"\nРентабельность")

# ROE 
roe = info.get('returnOnEquity', 'Нет данных')
if roe != 'Нет данных' and roe is not None:
    print(f"ROE (рентабельность капитала): {roe * 100:.2f}%")
else:
    print(f"ROE (рентабельность капитала): Нет данных")

# ROA
roa = info.get('returnOnAssets', 'Нет данных')
if roa != 'Нет данных' and roa is not None:
    print(f"ROA (рентабельность активов): {roa * 100:.2f}%")
else:
    print(f"ROA (рентабельность активов): Нет данных")

# Валовая маржа
gross_margin = info.get('grossMargins', 'Нет данных')
if gross_margin != 'Нет данных' and gross_margin is not None:
    print(f"Валовая маржа: {gross_margin * 100:.2f}%")
else:
    print(f"Валовая маржа: Нет данных")

# Операционная маржа
operating_margin = info.get('operatingMargins', 'Нет данных')
if operating_margin != 'Нет данных' and operating_margin is not None:
    print(f"Операционная маржа: {operating_margin * 100:.2f}%")
else:
    print(f"Операционная маржа: Нет данных")

print(f"\nФинансовая устойчивость")

# Отношение долга к капиталу
debt_to_equity = info.get('debtToEquity', 'Нет данных')
if debt_to_equity != 'Нет данных':
    print(f"Долг/Капитал: {debt_to_equity:.2f}")
else:
    print(f"Долг/Капитал: {debt_to_equity}")

# Быстрая ликвидность
quick_ratio = info.get('quickRatio', 'Нет данных')
if quick_ratio != 'Нет данных':
    print(f"Быстрая ликвидность: {quick_ratio:.2f}")
else:
    print(f"Быстрая ликвидность: {quick_ratio}")

# Текущая ликвидность
current_ratio = info.get('currentRatio', 'Нет данных')
if current_ratio != 'Нет данных':
    print(f"Текущая ликвидность: {current_ratio:.2f}")
else:
    print(f"Текущая ликвидность: {current_ratio}")

# График
plt.figure(figsize=(10, 5))
plt.plot(data.index, data['Close'], color='#7851A9', linewidth=2)
plt.title(f"Цена акций {ticker.upper()} за год")
plt.xlabel("Дата")
plt.ylabel("Цена ($)")
plt.grid(True, alpha=0.3)
plt.show()

print("Анализ завершен ʕ•ᴥ•ʔ")
print("Спасибо, что попробовали продукт от Галочкина cupr1te Марка")