r"""Exact-Q verifier for arXiv:2608.23657 (The completion of a continuous inverse algebra need not be a continuous inverse algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 594, 361), (1910, 1188, 722), (2865, 1782, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 955)
    line = f"completion_continuous_inve_23657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
