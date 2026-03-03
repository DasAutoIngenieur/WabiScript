from wabi_core import Mono
from wabi_lexer import WabiLexer

class Kiln:
    def __init__(self):
        self.world_state = {} 
        self.lexer = WabiLexer()

    def ensure_exists(self, name):
        if name not in self.world_state:
            print(f"[!] Crack: '{name}' was never born.")
            self.world_state[name] = Mono(name, 0)
            self.world_state[name].kintsugi(50)

    def handle_en(self, tokens, index):
        try:
            var1_name = tokens[index+1][1]
            var2_name = tokens[index+3][1]
            self.ensure_exists(var1_name)
            self.ensure_exists(var2_name)
            
            v1, v2 = self.world_state[var1_name], self.world_state[var2_name]
            
            # TRIGGER THE ECHO: They influence each other before the check
            v1.echo(v2)
            
            if v1.en(v2):
                print(f"[*] En: {var1_name} and {var2_name} share a fate.")
        except Exception as e:
            print(f"[*] Kintsugi: A connection was too frayed to read.")

    def handle_nagare(self, tokens, index):
        try:
            var_name = tokens[index+1][1]
            operator = tokens[index+2][1]
            target_val = float(tokens[index+3][1])
            
            # Capture the block until 'MA' (empty line)
            block = []
            curr = index + 4
            while curr < len(tokens) and tokens[curr][0] != "MA":
                block.append(tokens[curr])
                curr += 1
            
            # The Flow Loop
            for _ in range(100): # Safety limit
                self.ensure_exists(var_name)
                val = self.world_state[var_name].atai
                if (operator == "<" and val >= target_val) or (operator == ">" and val <= target_val):
                    break
                
                # Execute block: Look for 'sabi [name]'
                for b_i, (b_type, b_val) in enumerate(block):
                    if b_type == "AGE_MODIFIER":
                        t_name = block[b_i+1][1]
                        self.ensure_exists(t_name)
                        self.world_state[t_name].sabi()
            return curr
        except: return index + 1

    def fire(self, code):
        tokens = self.lexer.tokenize(code)
        i = 0
        while i < len(tokens):
            t_type, t_val = tokens[i]
            if t_type == "DECLARATION":
                self.world_state[tokens[i+1][1]] = Mono(tokens[i+1][1], tokens[i+3][1])
                i += 4
            elif t_type == "AGE_MODIFIER":
                name = tokens[i+1][1]
                self.ensure_exists(name)
                self.world_state[name].sabi(); i += 2
            elif t_type == "FLOW":
                i = self.handle_nagare(tokens, i)
            elif t_type == "CONDITION":
                self.handle_en(tokens, i); i += 5
            else: i += 1

    def display_garden(self):
        print("\n--- THE WABI GARDEN ---")
        for n, obj in self.world_state.items():
            print(f"[{n}] Value: {obj.atai:.2f} | Haku: {obj.haku:.2f}")