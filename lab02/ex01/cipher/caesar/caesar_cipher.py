
class CaesarCipher:
    def __init__(self, alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
        self.alphabet = alphabet

    def encrypt_text(self, text: str, key: int) -> str:
        alphabet_len = len(self.alphabet)
        text = text.upper()
        encrypted_text = []
        for letter in text:
          
            if letter in self.alphabet:
                letter_index = self.alphabet.index(letter)
                output_index = (letter_index + key) % alphabet_len
                output_letter = self.alphabet[output_index]
                encrypted_text.append(output_letter)
            else:
                encrypted_text.append(letter) 
        return "".join(encrypted_text)

    def decrypt_text(self, text: str, key: int) -> str:
        alphabet_len = len(self.alphabet)
        text = text.upper()
        decrypted_text = []
        for letter in text:
            if letter in self.alphabet:
                letter_index = self.alphabet.index(letter)
                output_index = (letter_index - key) % alphabet_len
                output_letter = self.alphabet[output_index]
                decrypted_text.append(output_letter)
            else:
                decrypted_text.append(letter)
        return "".join(decrypted_text)


cipher = CaesarCipher()
encrypted = cipher.encrypt_text("HELLO", 3)
print(f"Mã hóa: {encrypted}") 

decrypted = cipher.decrypt_text(encrypted, 3)
print(f"Giải mã: {decrypted}") 