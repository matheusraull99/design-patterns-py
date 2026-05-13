from creational.singleton import DatabaseConnection
from creational.factory import NotificacaoFactory
from structural.decorator import timer, cache
from behavioral.observer import EventBus, Logger, Auditor
from behavioral.strategy import Sorter, BubbleSort, QuickSort

print("\n=== CREATIONAL ===")
print("-- Singleton --")
db1 = DatabaseConnection(); db2 = DatabaseConnection()
print(f"  Mesma instância: {db1 is db2}")

print("\n-- Factory --")
for canal in ("email","sms","push"):
    NotificacaoFactory(canal).enviar("Olá, mundo!")

print("\n=== STRUCTURAL ===")
print("-- Decorator --")
@timer
@cache
def fibonacci(n):
    return n if n<=1 else fibonacci(n-1)+fibonacci(n-2)
print(f"  fib(30) = {fibonacci(30)}")
print(f"  fib(30) = {fibonacci(30)}  (cache hit)")

print("\n=== BEHAVIORAL ===")
print("-- Observer --")
bus = EventBus()
bus.subscribe("pedido.criado", Logger()); bus.subscribe("pedido.criado", Auditor())
bus.publish("pedido.criado", {"id":42,"total":150.0})

print("\n-- Strategy --")
sorter = Sorter(BubbleSort())
data = [64,34,25,12,22,11,90]
print(f"  BubbleSort: {sorter.sort(data)}")
sorter.set_strategy(QuickSort())
print(f"  QuickSort:  {sorter.sort(data)}")
