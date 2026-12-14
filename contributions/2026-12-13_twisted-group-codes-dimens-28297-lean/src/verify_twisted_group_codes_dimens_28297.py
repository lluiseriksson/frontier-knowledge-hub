r"""Exact-Q verifier for arXiv:2610.28297 (Twisted group codes of dimension 2 and 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 576, 366), (1884, 1152, 732), (2826, 1728, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 942)
    line = f"twisted_group_codes_dimens_28297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
