
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not hasattr(self, "count"):
            self.count = 0


obj1 = Singleton()
obj2 = Singleton()

print("obj1과 obj2는 같은 객체인가?", obj1 is obj2)

obj1.count = 10

print("obj1의 count:", obj1.count)
print("obj2의 count:", obj2.count)
