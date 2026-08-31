import customtkinter as ctk
from decoder import binary_to_text
from encoder import text_to_binary

received_bits = ""
shannon_fano_codes = {}


def transmit_bits(binary_data, index=0):
    global received_bits
    global shannon_fano_codes

    if index == 0:
        received_bits = ""

    if index >= len(binary_data):
        led_status.configure(text="💡 LED: OFF")
        light_beam.configure(text="○  ○  ○  ○  ○  ○  ○")
        photodiode_status.configure(text="📡 PHOTODIODE: WAITING")
        progress_label.configure(
            text=f"Transmission Complete ({len(binary_data)} bits)"
        )
        status_label.configure(text="Status: Idle / Ready")

        decoded_message = binary_to_text(received_bits, shannon_fano_codes)
        received_box.configure(state="normal")
        received_box.delete("1.0", "end")
        received_box.insert("1.0", decoded_message)
        received_box.configure(state="disabled")
        return

    current_bit = binary_data[index]

    if current_bit == "1":
        led_status.configure(text="💡 LED: ON")
        light_beam.configure(text="●  ●  ●  ●  ●  ●  ●")
        photodiode_status.configure(text="📡 PHOTODIODE: LIGHT DETECTED")
        received_bits += "1"
    else:
        led_status.configure(text="💡 LED: OFF")
        light_beam.configure(text="○  ○  ○  ○  ○  ○  ○")
        photodiode_status.configure(text="📡 PHOTODIODE: NO LIGHT")
        received_bits += "0"

    progress_label.configure(
        text=f"Bit {index + 1}/{len(binary_data)} | Signal: Bit '{current_bit}'"
    )
    app.after(250, lambda: transmit_bits(binary_data, index + 1))


def send_message():
    global shannon_fano_codes

    message = message_box.get("1.0", "end-1c").strip()

    if message == "":
        status_label.configure(text="Status: Input string empty")
        return

    (
        binary_data,
        shannon_fano_codes,
        efficiency,
        entropy,
        avg_len,
        frequency,
        step_history,
        max_depth,
        char_details,
    ) = text_to_binary(message)

    # 1. Update Bitstream
    binary_display.configure(state="normal")
    binary_display.delete("1.0", "end")
    binary_display.insert("1.0", binary_data)
    binary_display.configure(state="disabled")

    # 2. Build Comprehensive Matrix & Math Report
    total_chars = len(message)
    ascii_total_bits = total_chars * 8
    shannon_fano_bits = len(binary_data)
    bandwidth_saved = (
        ((ascii_total_bits - shannon_fano_bits) / ascii_total_bits) * 100
        if ascii_total_bits > 0
        else 0
    )

    # STEP 1: MATRIX TABLE
    step_headers = [f"Step {d}" for d in range(1, max_depth + 1)]
    step_cols_header = " | ".join([f"{h:<6}" for h in step_headers])

    report = "=== STEP 1: SHANNON-FANO ENCODING MATRIX TABLE ===\n"
    report += f"{'Symbol':<8} | {'Probability':<11} | {step_cols_header} | {'Code':<8}\n"
    header_len = 8 + 3 + 11 + 3 + len(step_cols_header) + 3 + 8
    report += "-" * header_len + "\n"

    for item in char_details:
        c_repr = repr(item["char"])
        step_vals = " | ".join([
            f"{step_history[item['char']].get(d, ''):^6}"
            for d in range(1, max_depth + 1)
        ])
        report += f"{c_repr:<8} | {item['prob']:<11.3f} | {step_vals} | {item['code']:<8}\n"

    report += "-" * header_len + "\n\n"

    # STEP 2: PER-SYMBOL ENTROPY & CODE LENGTH CONTRIBUTION
    report += "=== STEP 2: SYMBOL-LEVEL INFORMATION METRICS ===\n"
    report += f"{'Symbol':<8} | {'Count':<6} | {'P(x)':<7} | {'Length':<6} | {'-P(x)*log2 P(x)':<16}\n"
    report += "-" * 55 + "\n"

    for item in char_details:
        c_repr = repr(item["char"])
        report += f"{c_repr:<8} | {item['count']:<6} | {item['prob']:<7.3f} | {item['length']:<6} | {item['entropy_contrib']:<16.4f}\n"

    report += "-" * 55 + "\n\n"

    # STEP 3: DERIVATIONS & FORMULAS
    report += "=== STEP 3: INFORMATION THEORY FORMULA BREAKDOWNS ===\n"
    report += f"1. Message Length (N)       : {total_chars} symbols\n"
    report += (
        f"2. Theoretical Entropy H(X) : -Σ P(x) log2 P(x) = {entropy:.4f}"
        " bits/symbol\n"
    )
    report += (
        f"3. Avg Codeword Length (L)  : Σ P(x) * len(x)   = {avg_len:.4f}"
        " bits/symbol\n"
    )
    report += (
        f"4. Coding Efficiency (η)    : [H(X) / L] * 100  ="
        f" {efficiency:.2f}%\n\n"
    )

    # STEP 4: BANDWIDTH & OPTICAL PAYLOAD REDUCTION
    report += "=== STEP 4: STANDARD ASCII VS SHANNON-FANO COMPARISON ===\n"
    report += f"• Standard ASCII Payload (8 bits/char) : {ascii_total_bits} bits\n"
    report += f"• Shannon-Fano Compressed Payload      : {shannon_fano_bits} bits\n"
    report += f"• Net Optical Bandwidth Savings        : {bandwidth_saved:.2f}%\n"

    backend_display.configure(state="normal")
    backend_display.delete("1.0", "end")
    backend_display.insert("1.0", report)
    backend_display.configure(state="disabled")

    status_label.configure(text="Status: Transmitting Light Signals...")
    transmit_bits(binary_data)


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("LiFi Chat System & Shannon-Fano Matrix Inspector")
app.geometry("1380x700")
app.resizable(False, False)

# Main Container Split into Left (Chat GUI) and Right (Backend Math Inspector)
left_panel = ctk.CTkFrame(app, width=580)
left_panel.pack(side="left", padx=(15, 5), pady=15, fill="both", expand=True)

right_panel = ctk.CTkFrame(app, width=760)
right_panel.pack(side="right", padx=(5, 15), pady=15, fill="both", expand=True)

# ----------------- LEFT PANEL: CHAT & OPTICAL CHANNEL -----------------
title_left = ctk.CTkLabel(
    left_panel, text="LiFi OPTICAL CHAT SYSTEM", font=("Arial", 20, "bold")
)
title_left.pack(pady=(10, 5))

chat_frame = ctk.CTkFrame(left_panel)
chat_frame.pack(padx=10, pady=5, fill="x")

# Computer A
comp_a = ctk.CTkFrame(chat_frame)
comp_a.pack(side="left", padx=5, pady=5, fill="both", expand=True)

ctk.CTkLabel(
    comp_a, text="COMPUTER A (Tx)", font=("Arial", 14, "bold")
).pack(pady=5)
message_box = ctk.CTkTextbox(comp_a, width=240, height=100)
message_box.pack(padx=5, pady=5)
send_button = ctk.CTkButton(
    comp_a, text="TRANSMIT", width=120, command=send_message
)
send_button.pack(pady=5)

# Computer B
comp_b = ctk.CTkFrame(chat_frame)
comp_b.pack(side="right", padx=5, pady=5, fill="both", expand=True)

ctk.CTkLabel(
    comp_b, text="COMPUTER B (Rx)", font=("Arial", 14, "bold")
).pack(pady=5)
received_box = ctk.CTkTextbox(comp_b, width=240, height=100)
received_box.pack(padx=5, pady=5)
received_box.configure(state="disabled")

# Optical Hardware Channel Visualizer
channel_frame = ctk.CTkFrame(left_panel)
channel_frame.pack(padx=10, pady=10, fill="x")

ctk.CTkLabel(
    channel_frame, text="PHYSICAL OPTICAL CHANNEL", font=("Arial", 14, "bold")
).pack(pady=5)
led_status = ctk.CTkLabel(
    channel_frame, text="💡 LED: OFF", font=("Arial", 16, "bold")
)
led_status.pack(pady=2)

light_beam = ctk.CTkLabel(
    channel_frame,
    text="○  ○  ○  ○  ○  ○  ○",
    font=("Arial", 16),
)
light_beam.pack(pady=2)

photodiode_status = ctk.CTkLabel(
    channel_frame, text="📡 PHOTODIODE: WAITING", font=("Arial", 14, "bold")
)
photodiode_status.pack(pady=2)

progress_label = ctk.CTkLabel(
    channel_frame, text="Bit 0/0", font=("Arial", 12)
)
progress_label.pack(pady=(2, 8))

# Transmitted Bitstream Frame
bitstream_frame = ctk.CTkFrame(left_panel)
bitstream_frame.pack(padx=10, pady=5, fill="x")

ctk.CTkLabel(
    bitstream_frame,
    text="Transmitted OOK Binary Stream:",
    font=("Arial", 12, "bold"),
).pack(anchor="w", padx=10, pady=(5, 0))
binary_display = ctk.CTkTextbox(bitstream_frame, height=45)
binary_display.pack(padx=10, pady=5, fill="x")
binary_display.configure(state="disabled")

status_label = ctk.CTkLabel(
    left_panel, text="Status: Ready", font=("Arial", 13, "bold")
)
status_label.pack(pady=5)

# ----------------- RIGHT PANEL: BACKEND MATHEMATICS -----------------
ctk.CTkLabel(
    right_panel,
    text="BACKEND ENCODING & INFORMATION THEORY INSPECTOR",
    font=("Arial", 16, "bold"),
).pack(pady=(10, 5))

backend_display = ctk.CTkTextbox(
    right_panel, font=("Consolas", 10), wrap="none"
)
backend_display.pack(padx=10, pady=10, fill="both", expand=True)
backend_display.configure(state="disabled")

app.mainloop()