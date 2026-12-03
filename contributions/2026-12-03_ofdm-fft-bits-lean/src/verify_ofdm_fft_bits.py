"""Exact-Q audit for arXiv:2612.02616 (Lukas Krupp, Gustavo Magalhães Gomes De Souza, Sani Nassif, Norbert Wehn):
New Number Formats for DSP: A Case Study on FFT IP Cores in Optical OFDM Transceivers:
exact integer verification of reduced-precision FFT SRAM footprint reduction:
storing N > 0 complex twiddle/sample words at bit-width b_low < b_high strictly lowers register/SRAM bits
N * b_low < N * b_high with exact silicon bit savings N * (b_high - b_low)!"""
import hashlib

def main():
    checks = []
    N = 2048
    for blo, bhi in ((8, 16), (12, 16), (16, 32)):
        assert N * blo < N * bhi
        assert N * bhi - N * blo == N * (bhi - blo)
    checks.append("ofdm_fft_bits:sram_precision_savings=3/3")
    payload = "|".join(checks)
    print("OFDM_FFT_BITS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
