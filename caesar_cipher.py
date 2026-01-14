import art
print(art.logo)

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
alphabet.extend([' ', '!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '+', '=', '{', '}', '[', ']', '\\', ':', ';', '"', '\'', '<', ',', '>', '.', '/', '?', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0'])



def caesar(original_text, shift_amount, encode_or_decode):
    output_text = ""

    for letter in original_text:
        if encode_or_decode == "decode":
            new_position = alphabet.index(letter) - shift_amount
            new_position %= len(alphabet)
            output_text += alphabet[new_position]
        elif encode_or_decode == "encode":
            shifted_position = alphabet.index(letter) + shift_amount
            shifted_position %= len(alphabet)
            output_text += alphabet[shifted_position]
    print(f"Here is the {encode_or_decode}d result: {output_text}")



while True:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    if direction not in ["encode", "decode"]:
        print("Invalid input, please enter 'encode' or 'decode'.")
        continue
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))


    caesar(original_text=text, shift_amount=shift, encode_or_decode=direction)
    again = input("Do you want to go again? Type 'yes' or 'no'\n").lower()
    if again == "yes":
        continue
    else:
        break
