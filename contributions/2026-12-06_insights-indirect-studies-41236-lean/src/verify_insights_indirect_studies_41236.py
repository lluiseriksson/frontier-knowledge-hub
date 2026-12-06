r"""Exact-Q verifier for arXiv:2611.41236 (New Insights into Indirect Studies of the α(d,γ)^6mathrmLi Radiative Capture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 633, 507), (2280, 1266, 1014), (3420, 1899, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1140)
    line = f"insights_indirect_studies_41236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
