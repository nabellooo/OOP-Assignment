class CustomerInfo:

    def __init__(self, customer_id, customer_name,
                 phone_number, email):

        self.customer_id = customer_id
        self.customer_name = customer_name
        self.phone_number = phone_number
        self.email = email

    def register_customer(self):
        print("Customer registered successfully!")

    def update_customer_info(self):
        print("Customer information updated!")

    def display_customer_info(self):
        print("Customer Name:", self.customer_name)
        print("Phone Number:", self.phone_number)
        print("Email:", self.email)
        