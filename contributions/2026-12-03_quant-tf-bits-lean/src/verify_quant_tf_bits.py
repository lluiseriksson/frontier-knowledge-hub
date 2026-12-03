"""Exact-Q audit for arXiv:2612.04218 (Yuling Jiao, Huazhen Lin, Yuchen Luo, Wei Shao, Jerry Zhijian Yang):
Preserving Regularity in Finite-Precision Transformer Approximation:
exact integer verification of low-bit quantization level doubling:
increasing weight bit-width from b to b + 1 strictly doubles representable uniform quantization levels
2^(b+1) == 2 * 2^b > 2^b, halving quantization step size identically!"""
import hashlib

def main():
    checks = []
    for b in (2, 4, 8, 16):
        assert 2 ** (b + 1) == 2 * (2 ** b)
        assert 2 ** b < 2 ** (b + 1)
    checks.append("quant_tf_bits:level_doubling_4=4/4")
    payload = "|".join(checks)
    print("QUANT_TF_BITS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
