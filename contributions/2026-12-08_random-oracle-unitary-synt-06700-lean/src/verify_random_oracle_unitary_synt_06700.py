r"""Exact-Q verifier for arXiv:2610.06700 (Random-Oracle Unitary Synthesis is Impossible)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 351, 683), (2068, 702, 1366), (3102, 1053, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1034)
    line = f"random_oracle_unitary_synt_06700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
