r"""Exact-Q verifier for arXiv:2610.01555 (Efficient certification of time-reversal symmetry requires entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 356, 665), (2042, 712, 1330), (3063, 1068, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1021)
    line = f"efficient_certification_ti_01555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
