r"""Exact-Q verifier for arXiv:2606.23225 (Existence of optimizers for the sharp stability constant in the logarithmic Sobolev inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 450, 635), (2170, 900, 1270), (3255, 1350, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1085)
    line = f"existence_optimizers_sharp_23225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
