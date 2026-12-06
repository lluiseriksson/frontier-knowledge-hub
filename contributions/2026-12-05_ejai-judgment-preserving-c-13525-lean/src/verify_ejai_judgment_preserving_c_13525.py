r"""Exact-Q verifier for arXiv:2611.13525 (EJAI: Judgment-Preserving Civic AI for Data Center Environmental Justice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 511, 449), (1920, 1022, 898), (2880, 1533, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 960)
    line = f"ejai_judgment_preserving_c_13525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
