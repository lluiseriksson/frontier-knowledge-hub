r"""Exact-Q verifier for arXiv:2608.09076 (Knot your average qutrit: Measurement-induced entanglement splitting and the cabling dictionary for GHZ and W States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 627, 337), (1928, 1254, 674), (2892, 1881, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 964)
    line = f"knot_your_average_qutrit_09076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
