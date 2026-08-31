# LiFi Optical Chat System with Shannon-Fano Coding Simulator

An interactive desktop application simulating an end-to-end Light Fidelity (LiFi) optical wireless text communication link. The application compresses text messages using top-down recursive Shannon-Fano source coding before modulating the bitstream across a visual On-Off Keying (OOK) LED-to-Photodiode channel.

---

## Key Features

- **Shannon-Fano Variable-Length Encoding:** Dynamically calculates character probabilities and builds prefix-free codebooks to minimize bitstream length.
- **Visual Optical Channel:** Simulates physical layer On-Off Keying (OOK) bit-by-bit using animated LED states, light beam indicators, and photodiode detection.
- **Information Theory Inspector:** Displays real-time calculations for Shannon Entropy $H(X)$, Average Codeword Length $L$, Coding Efficiency ($\eta\%$), and Optical Bandwidth Savings ($\%$) compared to standard 8-bit ASCII.
- **Dynamic Partition Matrix:** Renders step-by-step codebook construction trees for transparent verification of the compression algorithm.

---

## Communication Process

```
Computer A (Tx) ──> Probability Analysis ──> Shannon-Fano Encoder ──> OOK Bitstream
                                                                             │
Reconstructed Text <── Prefix Decoder <── Photodiode Rx <── Optical LED Beam ┘
```

1. **Input Ingestion:** The user enters a text message at Computer A (Transmitter).
2. **Frequency & Probability Analysis:** Character counts $f(x_i)$ and probabilities $P(x_i) = \frac{f(x_i)}{N}$ are calculated and sorted in descending order.
3. **Shannon-Fano Partitioning:** The symbol set is recursively partitioned into subgroups minimizing probability differences ($\Delta P$) to assign binary bits (`0` for upper group, `1` for lower group).
4. **OOK Modulation:** The compressed binary bitstream is transmitted sequentially across the optical channel:
   - **Binary 1** $\rightarrow$ LED ON $\rightarrow$ Photodiode Light Detected
   - **Binary 0** $\rightarrow$ LED OFF $\rightarrow$ Photodiode No Light
5. **Prefix Decoding:** Computer B (Receiver) buffers incoming bits and decodes characters using dictionary-based prefix matching.
6. **Performance Metric Calculation:** Real-time entropy, code efficiency, and optical bandwidth savings are calculated and rendered in the Inspector panel.

---

## Information Theory Metrics

| Metric | Formula | Description |
| :--- | :--- | :--- |
| **Character Probability** | $P(x_i) = \frac{f(x_i)}{N}$ | Relative frequency of character $x_i$ |
| **Shannon Entropy** | $H(X) = -\sum P(x_i) \log_2 P(x_i)$ | Theoretical minimum average bits/symbol |
| **Average Codeword Length** | $L = \sum P(x_i) l(x_i)$ | Achieved average bit length per symbol |
| **Coding Efficiency** | $\eta = \left(\frac{H(X)}{L}\right) \times 100\%$ | Proximity of generated code to theoretical limit |
| **Bandwidth Savings** | $\left(\frac{B_{\text{ASCII}} - B_{\text{SF}}}{B_{\text{ASCII}}}\right) \times 100\%$ | Percentage reduction in optical pulses vs. 8-bit ASCII |

---

## System Flowchart

```text
       +-------------------------------------------------------------+
       |               START: System Launch (main.py)                |
       +-------------------------------------------------------------+
                                      |
                                      v
       +-------------------------------------------------------------+
       | 1. INPUT TEXT INGESTION                                     |
       | • User types message into Computer A text area              |
       | • Trigger send_message() callback                           |
       +-------------------------------------------------------------+
                                      |
                                      v
       +-------------------------------------------------------------+
       | 2. PROBABILITY & FREQUENCY ANALYSIS                         |
       | • Compute character counts f(x_i) and total symbols N       |
       | • Calculate probabilities P(x_i) = f(x_i) / N               |
       | • Sort symbols descending by probability                    |
       +-------------------------------------------------------------+
                                      |
                                      v
       +-------------------------------------------------------------+
       | 3. RECURSIVE SHANNON-FANO ENCODING                          |
       | • Find optimal split point minimizing |P_left - P_right|    |
       | • Assign '0' to upper group, '1' to lower group             |
       | • Record partition assignments in step_history map          |
       | • Recursively split subgroups until single-symbol leaves    |
       +-------------------------------------------------------------+
                                      |
                                      v
       +-------------------------------------------------------------+
       | 4. METRICS & BITSTREAM GENERATION                           |
       | • Convert original text into compressed binary bitstream    |
       | • Compute Entropy H(X), Avg Length L, Efficiency (η%)       |
       | • Compute Optical Bandwidth Savings (%) vs 8-bit ASCII      |
       +-------------------------------------------------------------+
                                      |
          +---------------------------+---------------------------+
          |                                                       |
          v                                                       v
+-----------------------------------+   +-----------------------------------+
| 5. BACKEND INSPECTOR PANEL        |   | 6. LIFI OPTICAL CHANNEL LOOP      |
| • Generate Step 1: Matrix Table   |   | • Bit '1' -> LED: ON  | Beam: ●   |
| • Generate Step 2: Symbol Metrics |   | • Bit '0' -> LED: OFF | Beam: ○   |
| • Render Step 3 & 4: Formulas     |   | • Pulse photodiode detector UI    |
| • Update backend_display textbox  |   | • 250ms asynchronous delay loop   |
+-----------------------------------+   +-----------------------------------+
                                                  |
                                                  v
                                        +-----------------------------------+
                                        | 7. RECEIVER DECODING (Rx)         |
                                        | • Buffer received bitstream       |
                                        | • Match prefix codes via lookup   |
                                        | • Reconstruct original string     |
                                        +-----------------------------------+
                                                  |
                                                  v
                                        +-----------------------------------+
                                        | 8. RECONSTRUCTED OUTPUT           |
                                        | • Insert message into Rx textbox  |
                                        | • Reset LED hardware to Idle      |
                                        +-----------------------------------+
                                                  |
                                                  v
                                      +-------------------------------------+
                                      |      END: Simulation Finished       |
                                      +-------------------------------------+
```

---

## Technologies Used

- **Language:** Python 3.x
- **GUI Framework:** CustomTkinter
- **Algorithms:** Shannon-Fano Source Coding, Prefix Code Matching
- **Communication Protocol:** Optical On-Off Keying (OOK)
- **Version Control:** Git, GitHub

---

## Project Structure

| File | Function |
| :--- | :--- |
| `main.py` | GUI architecture, event loop, optical visualization state machines |
| `encoder.py` | Probability estimation, recursive Shannon-Fano partitioning, entropy & efficiency engine |
| `decoder.py` | Binary bitstream prefix-matching reconstruction |
| `requirements.txt` | Software dependencies (`customtkinter`) |
| `README.md` | Project documentation |

---

## Installation & Setup

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/tanvinaikkk/LiFi_Chat.git](https://github.com/tanvinaikkk/LiFi_Chat.git)
   cd LiFi_Chat
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Simulator:**
   ```bash
   python main.py
   ```

---

## System Demonstration

The user interface is split into three core zones:
- **Computer A (Transmitter):** Input textbox, probability generator, and compression trigger.
- **Optical Link Channel:** Animated LED transceiver, transmission speed control, and photodiode pulse meter.
- **Computer B (Receiver) & Inspector:** Reconstructed message box alongside step-by-step Shannon-Fano coding matrices and quantitative efficiency graphs.

---

## Future Enhancements

- Hardware integration using microcontrollers (Arduino/Raspberry Pi) and physical GPIO-driven LEDs/Photodiodes.
- Comparative analysis modules for Huffman Coding and LZW Compression.
- Channel noise injection (Additive White Gaussian Noise) and Forward Error Correction (FEC) implementation.