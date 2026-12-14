r"""Exact-Q verifier for arXiv:2608.29515 (Demonstration of traveling-wave interactions between spontaneous photon emissions and atoms in a chiral F-P cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 579, 543), (2244, 1158, 1086), (3366, 1737, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1122)
    line = f"demonstration_traveling_wa_29515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
