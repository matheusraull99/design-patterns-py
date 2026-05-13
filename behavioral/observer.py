from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, event: str, data: dict): ...

class EventBus:
    def __init__(self): self._subs: dict[str, list[Observer]] = {}
    def subscribe(self, event: str, obs: Observer):
        self._subs.setdefault(event,[]).append(obs)
    def publish(self, event: str, data: dict):
        for obs in self._subs.get(event,[]): obs.update(event,data)

class Logger(Observer):
    def update(self, event, data): print(f"  [Logger] {event}: {data}")

class Auditor(Observer):
    def update(self, event, data): print(f"  [Audit] Evento registrado: {event}")
