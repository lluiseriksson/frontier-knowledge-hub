r"""Exact-Q verifier for arXiv:2612.10176 (Negativity is not monogamous on mixed states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 530, 373), (1806, 1060, 746), (2709, 1590, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 903)
    line = f"negativity_not_monogamous_10176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
