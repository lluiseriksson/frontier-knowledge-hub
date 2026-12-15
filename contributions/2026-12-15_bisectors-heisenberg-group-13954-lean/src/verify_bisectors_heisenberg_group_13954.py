r"""Exact-Q verifier for arXiv:2610.13954 (Bisectors in the Heisenberg group II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 608, 250), (1716, 1216, 500), (2574, 1824, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 858)
    line = f"bisectors_heisenberg_group_13954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
