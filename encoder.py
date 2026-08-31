import math

codes = {}
step_history = {}


def calculate_frequency(text):
    frequency = {}
    for char in text:
        frequency[char] = frequency.get(char, 0) + 1
    return frequency


def shannon_fano(symbols, depth=1):
    if len(symbols) <= 1:
        return

    total = sum(freq for _, freq in symbols)
    running = 0
    minimum_difference = float("inf")
    split_index = 0

    # Find optimal 50/50 frequency split point
    for i in range(len(symbols) - 1):
        running += symbols[i][1]
        difference = abs(running - (total - running))
        if difference < minimum_difference:
            minimum_difference = difference
            split_index = i + 1

    # Upper group gets '0' (Above split)
    for i in range(split_index):
        char = symbols[i][0]
        step_history[char][depth] = "0"
        codes[char] += "0"

    # Lower group gets '1' (Below split)
    for i in range(split_index, len(symbols)):
        char = symbols[i][0]
        step_history[char][depth] = "1"
        codes[char] += "1"

    # Recursive sub-splits
    shannon_fano(symbols[:split_index], depth + 1)
    shannon_fano(symbols[split_index:], depth + 1)


def generate_codes(text):
    global codes, step_history
    codes = {}
    frequency = calculate_frequency(text)
    symbols = sorted(frequency.items(), key=lambda x: x[1], reverse=True)

    codes = {char: "" for char, _ in symbols}
    step_history = {char: {} for char, _ in symbols}

    if len(symbols) == 1:
        codes[symbols[0][0]] = "0"
        step_history[symbols[0][0]][1] = "0"
    else:
        shannon_fano(symbols)

    max_depth = (
        max(
            (max(steps.keys()) if steps else 1)
            for steps in step_history.values()
        )
        if symbols
        else 1
    )

    return codes, frequency, step_history, max_depth


def calculate_coding_efficiency(frequency, codes, total_characters):
    entropy = 0
    average_code_length = 0
    char_details = []

    for char, freq in sorted(
        frequency.items(), key=lambda x: x[1], reverse=True
    ):
        prob = freq / total_characters
        char_entropy = -prob * math.log2(prob) if prob > 0 else 0
        entropy += char_entropy

        code_len = len(codes[char])
        average_code_length += prob * code_len

        char_details.append({
            "char": char,
            "count": freq,
            "prob": prob,
            "code": codes[char],
            "length": code_len,
            "entropy_contrib": char_entropy,
        })

    efficiency = (
        (entropy / average_code_length * 100) if average_code_length > 0 else 0
    )
    return entropy, average_code_length, efficiency, char_details


def text_to_binary(text):
    if not text:
        return "", {}, 0, 0, 0, {}, {}, 1, []

    codes, frequency, step_history, max_depth = generate_codes(text)
    binary_data = "".join(codes[char] for char in text)
    total_characters = len(text)

    entropy, average_code_length, efficiency, char_details = (
        calculate_coding_efficiency(frequency, codes, total_characters)
    )

    return (
        binary_data,
        codes,
        efficiency,
        entropy,
        average_code_length,
        frequency,
        step_history,
        max_depth,
        char_details,
    )