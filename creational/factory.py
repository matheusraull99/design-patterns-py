from abc import ABC, abstractmethod

class Notificacao(ABC):
    @abstractmethod
    def enviar(self, msg: str): ...

class Email(Notificacao):
    def enviar(self, msg): print(f"  [Email] {msg}")

class SMS(Notificacao):
    def enviar(self, msg): print(f"  [SMS] {msg}")

class Push(Notificacao):
    def enviar(self, msg): print(f"  [Push] {msg}")

def NotificacaoFactory(canal: str) -> Notificacao:
    return {"email":Email,"sms":SMS,"push":Push}[canal]()
