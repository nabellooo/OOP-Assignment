class Stall:

    def __init__(self, stall_id, stall_name,
                 stall_location, operating_hours):

        self.stall_id = stall_id
        self.stall_name = stall_name
        self.stall_location = stall_location
        self.operating_hours = operating_hours
        self.menu_items = []

    def display_stall_info(self):
        print("Stall:", self.stall_name)

    def update_stall_info(self):
        print("Stall information updated!")

    def add_menu_item(self, item):
        self.menu_items.append(item)

    def display_stall_menu(self):
        for item in self.menu_items:
            item.display_menu_item()


class MenuItem:

    def __init__(self, menu_item_id, item_name,
                 price, description):

        self.menu_item_id = menu_item_id
        self.item_name = item_name
        self.price = price
        self.description = description

    def display_menu_item(self):
        print(self.item_name, "- RM", self.price)

    def update_menu_item(self):
        print("Menu updated!")

    def update_price(self, new_price):
        self.price = new_price

    def check_availability(self):
        return True


class Drink(MenuItem):

    def __init__(self, menu_item_id, item_name,
                 price, description, size,
                 temperature, ice_level, sugar_level):

        super().__init__(
            menu_item_id, item_name, price, description
        )

        self.size = size
        self.temperature = temperature
        self.ice_level = ice_level
        self.sugar_level = sugar_level

    def select_size(self, size):
        self.size = size

    def set_temperature(self, temperature):
        self.temperature = temperature

    def customise_drink(self):
        print("Drink customised!")

    def calculate_size_price(self):
        return self.price

    def display_menu_item(self):
        print(self.item_name, "- RM", self.price)
        print("Size:", self.size)