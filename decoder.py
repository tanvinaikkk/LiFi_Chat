def binary_to_text(binary_data, codes):
    if not binary_data or not codes:
        return ""

    # Reverse the Shannon-Fano code table
    reverse_codes = {}

    for char, code in codes.items():
        reverse_codes[code] = char

    decoded_text = ""
    current_code = ""

    for bit in binary_data:
        current_code += bit

        if current_code in reverse_codes:
            decoded_text += reverse_codes[current_code]
            current_code = ""

    return decoded_text

    