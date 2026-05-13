def caesar_cipher(text, shift, mode):
    result = ""
    
    # Agar user decrypt karna chahta hai, toh shift ko negative kar dein
    if mode == 'decrypt':
        shift = -shift
    
    for char in text:
        # Check karein ke character ek letter hai (A-Z ya a-z)
        if char.isalpha():
            # 'A' ya 'a' ka ASCII number maloom karna (start point)
            start = ord('A') if char.isupper() else ord('a')
            
            # 1. (ord(char) - start): Letter ki position (0-25) nikali
            # 2. + shift: Shift value add ki
            # 3. % 26: Alphabet ke andar rehne ke liye modulo kiya
            new_char_code = (ord(char) - start + shift) % 26 + start
            result += chr(new_char_code)
        else:
            # Agar space, number ya symbol hai toh usay change nahi karna
            result += char
            
    return result

# --- User Interface ---
print("--- CovalentX Caesar Cipher Tool ---")
message = input("Message likhein: ")
shift_value = int(input("Shift number enter karein (e.g. 1-25): "))
choice = input("Kya karna chahte hain? (encrypt/decrypt): ").lower()

if choice in ['encrypt', 'decrypt']:
    output = caesar_cipher(message, shift_value, choice)
    print(f"\nAapka Result: {output}")
else:
    print("Ghalat choice! Sirf 'encrypt' ya 'decrypt' likhein.")