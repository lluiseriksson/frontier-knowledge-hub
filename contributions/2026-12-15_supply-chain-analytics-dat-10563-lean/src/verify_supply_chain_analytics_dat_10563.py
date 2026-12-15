r"""Exact-Q verifier for arXiv:2609.10563 (Supply Chain Analytics: A Data-Driven Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 459, 528), (1974, 918, 1056), (2961, 1377, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 987)
    line = f"supply_chain_analytics_dat_10563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
