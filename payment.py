from abc import ABC, abstractmethod


class Payment(ABC):

    def __init__(self, payment_id, payment_date,
                 payment_amount, payment_status):

        self.payment_id = payment_id
        self.payment_date = payment_date
        self.payment_amount = payment_amount
        self.payment_status = payment_status

    @abstractmethod
    def process_payment(self):
        pass

    def verify_payment(self):
        return True


class CashPayment(Payment):

    def __init__(self, payment_id, payment_date,
                 payment_amount, payment_status,
                 cash_received, change_amount):

        super().__init__(
            payment_id, payment_date,
            payment_amount, payment_status
        )

        self.cash_received = cash_received
        self.change_amount = change_amount

    def calculate_change(self):
        self.change_amount = (
            self.cash_received - self.payment_amount
        )
        return self.change_amount

    def confirm_cash_payment(self):
        return self.cash_received >= self.payment_amount

    def process_payment(self):
        print("Cash payment processed!")


class QRPayment(Payment):

    def __init__(self, payment_id, payment_date,
                 payment_amount, payment_status,
                 qr_reference):

        super().__init__(
            payment_id, payment_date,
            payment_amount, payment_status
        )

        self.qr_reference = qr_reference

    def generate_qr_code(self):
        print("QR code generated!")

    def verify_qr_payment(self):
        return True

    def process_payment(self):
        print("QR payment processed!")