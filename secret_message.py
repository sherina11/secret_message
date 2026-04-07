def encode(message, shift):
    result = ""

    for char in message:
        if char.isalpha():
            new_char = chr(ord(char) + shift)
            result += new_char
        else:
            result += char

    return result


def decode(message, shift):
    result = ""

    for char in message:
        if char.isalpha():
            new_char = chr(ord(char) - shift)
            result += new_char
        else:
            result += char

    return result


print("1. Encode Message")
print("2. Decode Message")

choice = input("Enter choice: ")

message = input("Enter message: ")
shift = int(input("Enter shift number: "))

if choice == "1":
    encoded = encode(message, shift)
    print("Encoded Message:", encoded)

elif choice == "2":
    decoded = decode(message, shift)
    print("Decoded Message:", decoded)

else:
    print("Invalid choice")