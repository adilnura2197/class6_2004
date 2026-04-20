#26
class Message:
    def __init__(self, text):
        self.text = text

    def send(self):
        print(f"Xabar yuborildi")

    def delete(self):
        print("Xabar o'chirildi")


m1 = Message("Salom Sebuwka")
m1.send()
m1.delete()


#27
class File:
    def __init__(self, name):
        self.name = name

    def open(self):
        print(f"{self.name} ochildi")

    def close(self):
        print(f"{self.name} yopildi")


f1 = File("file.txt")
f1.open()
f1.close()


#28
class DoorLock:
    def __init__(self, locked):
        self.locked = locked

    def lock(self):
        self.locked = True
        print("Qulflandi")

    def unlock(self):
        self.locked = False
        print("Ochildi")


d = DoorLock(True)
d.unlock()
d.lock()


#29
class Camera:
    def __init__(self, mode):
        self.mode = mode

    def capture(self):
        print("Rasm olindi")

    def switch_mode(self):
        print("Rejim o‘zgardi")


c = Camera("photo")
c.capture()
c.switch_mode()


#30
class Email:
    def __init__(self, address):
        self.address = address

    def send(self):
        print("Email yuborildi")

    def receive(self):
        print("Email qabul qilindi")


e = Email("test@gmail.com")
e.send()
e.receive()
