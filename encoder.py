def text_to_binary(text):
    binary_data = ""

    for character in text:
        ascii_value = ord(character)
        binary_value = format(ascii_value, "08b")
        binary_data += binary_value

    return binary_data
message = "HELLO"

result = text_to_binary(message)

print("Message:", message)
print("Binary:", result)