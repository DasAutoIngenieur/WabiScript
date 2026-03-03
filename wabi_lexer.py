import re

class WabiLexer:
    def __init__(self):
        # The core vocabulary of WabiScript
        self.vocabulary = {
            "mono": "DECLARATION",
            "en": "CONDITION",
            "nagare": "FLOW",
            "kaeru": "RETURN",
            "sabi": "AGE_MODIFIER",
            "ma": "VOID",
            "kintsugi": "PATCH"
        }

    def levenshtein(self, s1, s2):
        """Calculates the distance between two strings."""
        if len(s1) < len(s2): return self.levenshtein(s2, s1)
        if len(s2) == 0: return len(s1)
        previous_row = range(len(s2) + 1)
        for i, c1 in enumerate(s1):
            current_row = [i + 1]
            for j, c2 in enumerate(s2):
                insertions = previous_row[j + 1] + 1
                deletions = current_row[j] + 1
                substitutions = previous_row[j] + (c1 != c2)
                current_row.append(min(insertions, deletions, substitutions))
            previous_row = current_row
        return previous_row[-1]

    def tokenize(self, code):
        tokens = []
        # Clean the code but preserve lines for 'Ma' (Space)
        lines = code.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                tokens.append(("MA", None))
                continue
            
            # Simple regex to split words, numbers, and operators
            words = re.findall(r'[a-zA-Z_]\w*|\d+\.?\d*|[=~><!+\-*/]', line)
            
            for word in words:
                found = False
                # Check keywords first
                for key, token_type in self.vocabulary.items():
                    dist = self.levenshtein(word.lower(), key)
                    if dist == 0:
                        tokens.append((token_type, word))
                        found = True
                        break
                    elif dist == 1:
                        # The word is 'weathered' (misspelled but recognized)
                        tokens.append((token_type, word))
                        print(f"[!] Sabi: Recognized '{word}' as '{key}' through patina.")
                        found = True
                        break
                
                if not found:
                    # If it's a digit, it's a value; otherwise, it's an IDENTIFIER
                    if re.match(r'^\d', word):
                        tokens.append(("VALUE", word))
                    elif word in ["=", "~"]:
                        tokens.append(("OPERATOR", word))
                    else:
                        tokens.append(("IDENTIFIER", word))
        return tokens