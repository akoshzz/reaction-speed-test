import time, random, datetime

print("Старт")
time.sleep(3)
print("Стоп")

time.sleep(5)
print("Прошло 5 секунд")

start = time.time()
for i in range(10**6):
    pass
end = time.time()
print(end - start)

start = time.time()
name = input("Введите имя: ")
end = time.time()
print(name, end - start)

seconds = int(input("Введите количество секунд: "))
for i in range(seconds, -1, -1):
    print(i)
    time.sleep(1)
print("Время вышло!")

input("Нажмите Enter для старта")
start = time.time()
input("Нажмите Enter для остановки")
end = time.time()
print(end - start)

wait = random.randint(2,5)
print("Ждите...")
time.sleep(wait)
print("Жми!")
start = time.time()
input()
end = time.time()
print(end - start)

for i in range(5):
    print(time.strftime("%H:%M:%S"))
    time.sleep(1)

for i in range(5):
    print("Работаю...")
    time.sleep(2)

h = int(input("Часы: "))
m = int(input("Минуты: "))
while True:
    now = datetime.datetime.now()
    if now.hour == h and now.minute == m:
        print("Пора вставать!")
        break
    time.sleep(20)

