def binary_to_text(binary_data):
    text = ""

    # Process the binary data 8 bits at a time
    for i in range(0, len(binary_data), 8):
        byte = binary_data[i:i + 8]

        # Convert the 8-bit binary value to decimal
        ascii_value = int(byte, 2)

        # Convert the ASCII value to a character
        character = chr(ascii_value)

        text += character

    return text


# Test the decoder
binary = "0100100001000101010011000100110001001111"

result = binary_to_text(binary)

print("Binary:", binary)
print("Decoded text:", result)