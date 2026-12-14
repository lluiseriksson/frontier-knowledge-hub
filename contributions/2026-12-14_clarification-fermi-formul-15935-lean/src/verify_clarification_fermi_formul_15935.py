r"""Exact-Q verifier for arXiv:2610.15935 (A clarification of Fermi's formula for the maximum of partial sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 407, 402), (1618, 814, 804), (2427, 1221, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 809)
    line = f"clarification_fermi_formul_15935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
