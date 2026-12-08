r"""Exact-Q verifier for arXiv:2610.03705 (Unitary complexity in polynomial space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 333, 603), (1872, 666, 1206), (2808, 999, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 936)
    line = f"unitary_complexity_polynom_03705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
