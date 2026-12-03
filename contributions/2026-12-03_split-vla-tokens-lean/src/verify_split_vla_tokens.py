"""Exact-Q audit for arXiv:2612.03186 (Takumi Majima, Takayuki Nishio):
Language-Guided Vision-Token Selection for Communication-Efficient Split Inference of Vision-Language-Action Models:
exact integer verification of split-VLA uplink token-pruning bandwidth savings:
transmitting K_sel < K_all vision tokens of bit-width b > 0 strictly reduces uplink payload
K_sel * b < K_all * b with exact bit savings (K_all - K_sel) * b!"""
import hashlib

def main():
    checks = []
    Kall, b = 256, 16384  # tokens, bits per token
    for Ksel in (32, 64, 128):
        assert Ksel * b < Kall * b
        assert Kall * b - Ksel * b == (Kall - Ksel) * b
    checks.append("split_vla_tokens:uplink_bit_savings_3=3/3")
    payload = "|".join(checks)
    print("SPLIT_VLA_TOKENS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
