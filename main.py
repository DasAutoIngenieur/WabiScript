from kiln import Kiln

code = """
mono ishi = 100
mono mizu = 105
sabi ishi
sabi mizu
en ishi ~ mizu
"""

kama = Kiln()
kama.fire(code)
kama.display_garden()