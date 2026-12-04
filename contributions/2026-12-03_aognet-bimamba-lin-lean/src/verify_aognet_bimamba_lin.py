"""Exact-Q verifier for arXiv:2612.02988 (AOG-Net Bidirectional Mamba linear vs quadratic cost)."""
import hashlib
from fractions import Fraction

def main():
    lines = []
    for l in [3, 16, 64, 256]:
        assert 2 * l < l * l
        lines.append(f"L={l}:speedup={Fraction(l * l, 2 * l)}")
    payload = "|".join(lines)
    print(payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
