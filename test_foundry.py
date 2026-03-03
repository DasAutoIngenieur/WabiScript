from kiln import Kiln

wabi_code = """
mono wise_stone = 10
nagare wise_stone < 15
sabi wise_stone

mono new_leaf = 100
en wise_stone ~ new_leaf
"""

kama = Kiln()
kama.fire(wabi_code)
kama.display_garden()