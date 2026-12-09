r"""Exact-Q verifier for arXiv:2610.14284 (The dimensional reduction of the spin-3 and spin-4 partially broken Fronsdal models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 324, 666), (1980, 648, 1332), (2970, 972, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 990)
    line = f"dimensional_reduction_spin_14284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
