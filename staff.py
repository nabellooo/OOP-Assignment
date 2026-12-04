class Staff:

    def __init__(self, staff_id, staff_name, password):

        self.staff_id = staff_id
        self.staff_name = staff_name
        self.password = password

    def login(self):
        print("Staff logged in!")

    def logout(self):
        print("Staff logged out!")

    def view_stall_orders(self):
        print("Displaying stall orders...")


class StallAdmin(Staff):

    def __init__(self, staff_id, staff_name,
                 password, admin_level):

        super().__init__(staff_id, staff_name, password)
        self.admin_level = admin_level

    def add_menu_item(self):
        print("Menu item added!")

    def edit_menu_item(self):
        print("Menu item edited!")

    def delete_menu_item(self):
        print("Menu item deleted!")

    def update_menu_item(self):
        print("Menu item updated!")

    def view_sales_report(self):
        print("Displaying sales report...")


class KitchenStaff(Staff):

    def __init__(self, staff_id, staff_name,
                 password, station_name):

        super().__init__(staff_id, staff_name, password)
        self.station_name = station_name

    def view_order_queue(self):
        print("Viewing order queue...")

    def mark_order_preparing(self, order_id):
        print("Order", order_id, "is preparing")

    def mark_order_ready(self, order_id):
        print("Order", order_id, "is ready")


class Cashier(Staff):

    def __init__(self, staff_id, staff_name,
                 password, counter_no):

        super().__init__(staff_id, staff_name, password)
        self.counter_no = counter_no

    def confirm_payment(self, payment):
        return payment.verify_payment()

    def update_payment(self, payment):
        payment.payment_status = "Paid"

    def mark_order_completed(self, order_id):
        print("Order", order_id, "completed!")