class laptop:
    storagetye="ssd"
    def __init__(self,RAM,storage):
        self.RAM=RAM
        self.storage=storage
    @classmethod
    def get_storagetype(cls):
        print(f"Storage type is {cls.storagetye}")
    def get_info(self):
        print(f"Laptop with {self.RAM} RAM and {self.storage} storage of type {laptop.storagetye}")
l1=laptop("16GB","512GB")
l2=laptop("8GB","256GB")
l1.get_info()
l2.get_info()
l1.get_storagetype()
l2.get_storagetype()