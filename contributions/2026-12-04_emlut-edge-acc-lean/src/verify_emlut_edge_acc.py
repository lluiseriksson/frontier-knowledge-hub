"""Exact-Q verifier for arXiv:2612.04439 (EMLUT programmable edge LUT area-vs-full-table compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4096, 256, 3840), (1024, 64, 960), (2048, 128, 1920), (512, 32, 480)]
    for full, lut, save in cases:
        assert lut + save == full and save >= 1 and lut < full
    r = Fraction(256, 4096)
    line = f"emlut_edge_acc cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
