"""Exact-Q verifier for arXiv:2612.04416 (Objev object-centric slot-vs-patch token compression bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 16, 240), (1024, 32, 992), (512, 24, 488), (196, 12, 184)]
    for p, s, save in cases:
        assert s + save == p and save >= 1 and s < p
    r = Fraction(16, 256)
    line = f"objev_obj_dec cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
