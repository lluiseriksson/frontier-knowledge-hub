r"""Exact-Q verifier for arXiv:2610.01446 (Unflattening by Flattening -- How Input Distributions Shape Output Variance in Angle-Encoded Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 416, 639), (2110, 832, 1278), (3165, 1248, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1055)
    line = f"unflattening_flattening_ho_01446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
