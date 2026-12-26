import time

from app.tasks import analyze_text

start = time.perf_counter()

result1 = analyze_text.delay("dasfghtrewqwertfg  asddsdas as dadss qweqeq qwe qweq")
result2 = analyze_text.delay("dqwertfg  assdadss qwweqweq")
result3 = analyze_text.delay("dasf ght rewqwe rtf g  asddsdas as dadss qweqeq qwe qweq")

print(result1.id)
print(result2.id)
print(result3.id)

print(result1.state)
print(result2.state)
print(result3.state)

print(result1.get(timeout=30))
print(result2.get(timeout=30))
print(result3.get(timeout=30))

elapsed = time.perf_counter() - start

print(elapsed)