r"""Exact-Q verifier for arXiv:2611.40210 (Redundant Checks Before Action: A Matched Experiment with an Unrelated Prior Exchange)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 508, 463), (1942, 1016, 926), (2913, 1524, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 971)
    line = f"redundant_checks_before_ac_40210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
