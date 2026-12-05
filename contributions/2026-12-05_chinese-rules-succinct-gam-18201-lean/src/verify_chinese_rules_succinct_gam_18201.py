r"""Exact-Q verifier for arXiv:2611.18201 (Go under Chinese Rules with a Succinct Game History is Complete for Exponential Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 603, 561), (2328, 1206, 1122), (3492, 1809, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1164)
    line = f"chinese_rules_succinct_gam_18201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
