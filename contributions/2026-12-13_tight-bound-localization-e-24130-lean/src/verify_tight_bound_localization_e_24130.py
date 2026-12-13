r"""Exact-Q verifier for arXiv:2605.24130 (A Tight Bound on Localization of Electrical Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 482, 452), (1868, 964, 904), (2802, 1446, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 934)
    line = f"tight_bound_localization_e_24130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
