import random

class Mono:
    def __init__(self, name, value):
        self.name = name
        self.atai = float(value) # Raw Value
        self.haku = 0.0          # Character/Patina
        self.age_count = 0

    def sabi(self):
        """The aging process. Increases character and slightly drifts the value."""
        self.age_count += 1
        # Each 'sabi' call adds a random amount of patina
        self.haku += round(random.uniform(0.1, 0.3), 2)
        
        # Natural drift: The older it gets, the more the value 'vibrates'
        drift = (random.random() - 0.5) * (self.haku * 0.2)
        self.atai += drift
        return self.atai

    def echo(self, other):
        """High character variables influence lower ones."""
        if self.haku > other.haku:
            # Transfer a bit of character
            transfer = (self.haku - other.haku) * 0.1
            other.haku += round(transfer, 2)
            # Pull the other value slightly toward this one
            other.atai += (self.atai - other.atai) * 0.05
            print(f"[*] Echo: {self.name} is influencing {other.name}.")

    def en(self, other):
        """The Connection logic. Returns True if values are 'close enough'."""
        # The 'En' tolerance expands as Haku increases
        tolerance = 1.0 + self.haku + other.haku
        diff = abs(self.atai - other.atai)
        
        # Debug print to see the 'En' working in the background
        print(f"[*] Checking En: Diff is {diff:.2f}, Max Tolerance is {tolerance:.2f}")
        return diff <= tolerance

    def kintsugi(self, repair_val=0):
        """Repair a broken state with a gold value."""
        self.atai = float(repair_val)
        self.haku += 1.5 
        print(f"[*] Kintsugi: {self.name} has been mended with gold.")