class Student:

    def __init__(self, student_id, student_status):
        self.student_id = student_id
        self.student_status = student_status

    def save_student(self):
        print("Student saved!")

    def claim_student_voucher(self):
        print("Student voucher claimed!")


class Discount:

    def __init__(self, discount_id, discount_name,
                 discount_percentage, discount_amount):

        self.discount_id = discount_id
        self.discount_name = discount_name
        self.discount_percentage = discount_percentage
        self.discount_amount = discount_amount

    def calculate_discount(self):
        return self.discount_amount

    def validate_discount(self):
        return True


class StudentDiscount(Discount):

    def __init__(self, discount_id, discount_name,
                 discount_percentage, discount_amount,
                 verification_status):

        super().__init__(
            discount_id, discount_name,
            discount_percentage, discount_amount
        )

        self.verification_status = verification_status

    def verify_student_eligibility(self):
        return self.verification_status == "Verified"

    def apply_discount(self):
        print("Student discount applied!")