# LiFi Chat Application

A Python-based simulation of a LiFi (Light Fidelity) chat application that demonstrates the transmission of text messages between two computers using an LED and a photodiode with On-Off Keying (OOK).

## Project Overview

LiFi (Light Fidelity) is a wireless communication technology that uses light to transmit digital information. In this project, an LED is used as the optical transmitter and a photodiode is used as the optical receiver.

The simulation demonstrates how a text message can be converted into binary data, transmitted using On-Off Keying, detected by a simulated photodiode, and reconstructed as the original text at the receiving computer.

## Communication Process

The simulated communication follows these steps:

1. The user enters a text message in Computer A.
2. Each character is converted into its ASCII value.
3. The ASCII values are converted into 8-bit binary data.
4. On-Off Keying (OOK) is used to represent the binary data:
   - Binary 1 → LED ON
   - Binary 0 → LED OFF
5. The simulated photodiode detects the presence or absence of the optical signal.
6. The received binary data is reconstructed.
7. The binary data is converted back into text.
8. The original message is displayed on Computer B.

## System Block Diagram

Computer A
    │
    │ Text Message
    ▼
Text to Binary Encoder
    │
    │ Binary Data
    ▼
OOK Modulation
    │
    ▼
LED Transmitter
    │
    │ Optical Signal
    ▼
Photodiode Receiver
    │
    │ Received Binary Data
    ▼
Binary to Text Decoder
    │
    ▼
Computer B

## On-Off Keying (OOK)

On-Off Keying is a digital modulation technique in which the presence or absence of an optical signal represents binary information.

In this simulation:

- 1 → LED ON → Light detected by photodiode
- 0 → LED OFF → No light detected by photodiode

The LED switches between ON and OFF states according to the binary data being transmitted.

## Technologies Used

- Python
- CustomTkinter
- ASCII Encoding
- Binary Data Representation
- On-Off Keying (OOK)
- Git
- GitHub

## Project Files

| File | Description |
|------|-------------|
| main.py | Main graphical interface and LiFi simulation |
| encoder.py | Converts text messages into binary data |
| decoder.py | Converts received binary data back into text |
| requirements.txt | Contains the required Python package |
| README.md | Project documentation |

## How to Run

### 1. Clone the Repository

git clone https://github.com/tanvinaikkk/LiFi_Chat.git

### 2. Open the Project Folder

cd LiFi_Chat

### 3. Install the Required Package

pip install -r requirements.txt

### 4. Run the Application

python main.py

## Project Demonstration

The application includes:

- Computer A — Transmitter
- Computer B — Receiver
- Text-to-binary conversion
- OOK-based LED transmission
- Simulated photodiode detection
- Binary-to-text decoding
- Real-time transmission status
- Binary transmission monitor
- Optical channel visualization

## Future Scope

The current project focuses on demonstrating the basic principle of LiFi communication using On-Off Keying. The simulation can be extended in the future to include channel noise, bit errors, other digital modulation techniques, and an actual hardware-based LiFi communication system.

## Conclusion

This project demonstrates the basic working principle of LiFi communication through a software simulation. It shows how digital text information can be encoded into binary data, transmitted through variations in LED light intensity using On-Off Keying, detected by a photodiode, and decoded back into the original message.