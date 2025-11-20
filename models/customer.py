class Customer:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def customer_details(self):
        return f"Client : {self.name} - Téléphone : {self.phone}"