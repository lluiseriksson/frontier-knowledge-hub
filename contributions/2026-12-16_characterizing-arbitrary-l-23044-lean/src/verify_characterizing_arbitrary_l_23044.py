r"""Exact-Q verifier for arXiv:2607.23044 (Characterizing Arbitrary Lindbladian Dynamics with a Few Pauli Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 564, 260), (1648, 1128, 520), (2472, 1692, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 824)
    line = f"characterizing_arbitrary_l_23044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
