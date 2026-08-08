import customtkinter as ctk
from encoder import text_to_binary
from decoder import binary_to_text
received_bits = ""
def transmit_bits(binary_data, index=0):
    global received_bits

    # Start of transmission
    if index == 0:
        received_bits = ""

    # Transmission finished
    if index >= len(binary_data):

        led_status.configure(
            text="💡  LED: OFF"
        )

        light_beam.configure(
            text="○  ○  ○  ○  ○  ○  ○"
        )

        photodiode_status.configure(
            text="📡  PHOTODIODE: WAITING"
        )

        progress_label.configure(
            text=f"Transmission complete — {len(binary_data)} bits"
        )

        status_label.configure(
            text="Status: Transmission complete"
        )

        # Decode received binary data
        decoded_message = binary_to_text(received_bits)

        received_box.configure(state="normal")
        received_box.delete("1.0", "end")
        received_box.insert("1.0", decoded_message)
        received_box.configure(state="disabled")

        return

    # Get the current bit
    current_bit = binary_data[index]

    # -----------------------------
    # Simulated OOK Transmission
    # -----------------------------

    if current_bit == "1":

        # LED produces light
        led_status.configure(
            text="💡  LED: ON"
        )

        # Optical signal is present
        light_beam.configure(
            text="●  ●  ●  ●  ●  ●  ●"
        )

        # Photodiode detects light
        photodiode_status.configure(
            text="📡  PHOTODIODE: LIGHT DETECTED"
        )

        received_bits += "1"

    else:

        # LED is OFF
        led_status.configure(
            text="💡  LED: OFF"
        )

        # No optical signal
        light_beam.configure(
            text="○  ○  ○  ○  ○  ○  ○"
        )

        # Photodiode detects no light
        photodiode_status.configure(
            text="📡  PHOTODIODE: NO LIGHT"
        )

        received_bits += "0"

    # -----------------------------
    # Transmission Progress
    # -----------------------------

    progress_label.configure(
        text=f"Bit: {index + 1} / {len(binary_data)}"
        f"    Current bit: {current_bit}"
    )

    # -----------------------------
    # Schedule next bit
    # -----------------------------

    app.after(
        300,
        lambda: transmit_bits(binary_data, index + 1)
    )
def send_message():
    message = message_box.get("1.0", "end-1c").strip()

    if message == "":
        status_label.configure(text="Status: Please enter a message")
        return

    binary_data = text_to_binary(message)

    binary_display.configure(state="normal")
    binary_display.delete("1.0", "end")
    binary_display.insert("1.0", binary_data)
    binary_display.configure(state="disabled")

    status_label.configure(text="Status: Transmitting using OOK...")
    transmit_bits(binary_data)

# -----------------------------
# Application Settings
# -----------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# -----------------------------
# Main Application
# -----------------------------

app = ctk.CTk()

app.title("LiFi Chat Application")
app.geometry("1000x800")
app.resizable(False, False)


# -----------------------------
# Title
# -----------------------------

title = ctk.CTkLabel(
    app,
    text="LiFi CHAT APPLICATION",
    font=("Arial", 28, "bold")
)

title.pack(pady=(15, 10))


# -----------------------------
# Main Communication Area
# -----------------------------

main_frame = ctk.CTkFrame(app)

main_frame.pack(
    padx=25,
    pady=5,
    fill="both",
    expand=True
)


# -----------------------------
# Computer A
# -----------------------------

computer_a = ctk.CTkFrame(main_frame)

computer_a.pack(
    side="left",
    padx=20,
    pady=20,
    fill="both",
    expand=True
)

sender_title = ctk.CTkLabel(
    computer_a,
    text="COMPUTER A — TRANSMITTER",
    font=("Arial", 18, "bold")
)

sender_title.pack(pady=20)


message_box = ctk.CTkTextbox(
    computer_a,
    width=350,
    height=180
)

message_box.pack(padx=20, pady=10)


send_button = ctk.CTkButton(
    computer_a,
    text="SEND",
    width=150,
    height=40,
    command=send_message
)

send_button.pack(pady=20)


# -----------------------------
# Computer B
# -----------------------------

computer_b = ctk.CTkFrame(main_frame)

computer_b.pack(
    side="right",
    padx=20,
    pady=20,
    fill="both",
    expand=True
)

receiver_title = ctk.CTkLabel(
    computer_b,
    text="COMPUTER B — RECEIVER",
    font=("Arial", 18, "bold")
)

receiver_title.pack(pady=20)


received_box = ctk.CTkTextbox(
    computer_b,
    width=350,
    height=180
)

received_box.pack(padx=20, pady=10)

received_box.configure(state="disabled")


# -----------------------------
# Optical Channel
# -----------------------------

channel_frame = ctk.CTkFrame(app)

channel_frame.pack(
    padx=25,
    pady=5,
    fill="x"
)

channel_label = ctk.CTkLabel(
    channel_frame,
    text="OPTICAL COMMUNICATION CHANNEL",
    font=("Arial", 16, "bold")
)

channel_label.pack(pady=10)


# -----------------------------
# Optical Channel Visualization
# -----------------------------

led_status = ctk.CTkLabel(
    channel_frame,
    text="💡  LED: OFF",
    font=("Arial", 20, "bold")
)

led_status.pack(pady=(10, 5))


# Light beam / optical path

light_beam = ctk.CTkLabel(
    channel_frame,
    text="●      ●      ●      ●      ●      ●      ●",
    font=("Arial", 20)
)

light_beam.pack(pady=5)


channel_display = ctk.CTkLabel(
    channel_frame,
    text="LED  ─────────────────────────  PHOTODIODE",
    font=("Arial", 15, "bold")
)

channel_display.pack(pady=2)


photodiode_status = ctk.CTkLabel(
    channel_frame,
    text="📡  PHOTODIODE: WAITING",
    font=("Arial", 16, "bold")
)

photodiode_status.pack(pady=5)


# Transmission progress
progress_label = ctk.CTkLabel(
    channel_frame,
    text="Bit: 0 / 0",
    font=("Arial", 14)
)

progress_label.pack(pady=(5, 15))


# -----------------------------
# Status
# -----------------------------
# -----------------------------
# Transmission Monitor
# -----------------------------

monitor_frame = ctk.CTkFrame(app)

monitor_frame.pack(
    padx=25,
    pady=5,
    fill="x"
)

monitor_title = ctk.CTkLabel(
    monitor_frame,
    text="TRANSMISSION MONITOR",
    font=("Arial", 16, "bold")
)

monitor_title.pack(pady=(10, 5))


binary_display = ctk.CTkTextbox(
    monitor_frame,
    height=70
)

binary_display.pack(
    padx=20,
    pady=(5, 10),
    fill="x"
)

binary_display.configure(state="disabled")
status_label = ctk.CTkLabel(
    app,
    text="Status: READY",
    font=("Arial", 14)
)

status_label.pack(pady=(3, 10))


# -----------------------------
# Start Application
# -----------------------------

app.mainloop()