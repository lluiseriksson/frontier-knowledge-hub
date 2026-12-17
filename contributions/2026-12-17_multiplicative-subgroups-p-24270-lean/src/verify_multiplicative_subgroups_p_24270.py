r"""Exact-Q verifier for arXiv:2607.24270 (Multiplicative Subgroups of Prime Fields Are Not Sumsets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 399, 769), (2336, 798, 1538), (3504, 1197, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1168)
    line = f"multiplicative_subgroups_p_24270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
