s = 5000
sp = 6000
m = 10
incr = 0.03
m_capital = 0
l = 1 + incr
for z in range(m):
    m_capital += sp - s
    sp *= l
m_capital = int(m_capital)
print(f"Подушка безопасности, чтобы протянуть {m} месяцев без долгов:", m_capital)