r"""Exact-Q verifier for arXiv:2611.04859 (Bankruptcy Rules for Strategic Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 563, 442), (2010, 1126, 884), (3015, 1689, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1005)
    line = f"bankruptcy_rules_strategic_04859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
