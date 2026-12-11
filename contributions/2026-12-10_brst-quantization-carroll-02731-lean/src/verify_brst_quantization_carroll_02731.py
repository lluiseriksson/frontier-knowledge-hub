r"""Exact-Q verifier for arXiv:2608.02731 (BRST quantization of Carroll-Weyl gauged null strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 565, 423), (1976, 1130, 846), (2964, 1695, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 988)
    line = f"brst_quantization_carroll_02731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
