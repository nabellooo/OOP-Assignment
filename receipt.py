class CustomerOrder:

    def __init__(self, order_id, order_date,
                 order_status, total_amount,
                 voucher_code, discount_amount):

        self.order_id = order_id
        self.order_date = order_date
        self.order_status = order_status
        self.total_amount = total_amount
        self.voucher_code = voucher_code
        self.discount_amount = discount_amount
        self.order_items = []

    def create_order(self):
        print("Order created!")

    def add_menu_item(self, item):
        self.order_items.append(item)

    def calculate_total(self):
        self.total_amount = sum(
            item.price for item in self.order_items
        )
        return self.total_amount

    def apply_discount(self):
        self.total_amount -= self.discount_amount

    def update_order_status(self, status):
        self.order_status = status

    def cancel_order(self):
        self.order_status = "Cancelled"

    def apply_voucher(self, code, student_id):
        self.voucher_code = code
        print("Voucher applied!")


class Receipt:

    def __init__(self, receipt_id, receipt_date,
                 total_paid):

        self.receipt_id = receipt_id
        self.receipt_date = receipt_date
        self.total_paid = total_paid

    def generate_receipt(self):
        print("Receipt generated!")

    def display_receipt(self):
        print("Receipt ID:", self.receipt_id)
        print("Total Paid: RM", self.total_paid)

    def save_receipt(self):
        print("Receipt saved!")