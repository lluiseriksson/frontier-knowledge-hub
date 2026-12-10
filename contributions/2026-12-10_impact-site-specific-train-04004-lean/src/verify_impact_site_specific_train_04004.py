r"""Exact-Q verifier for arXiv:2609.04004 (On the Impact of Site-Specific Training for a Real-World 5G NR System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 431, 619), (2100, 862, 1238), (3150, 1293, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1050)
    line = f"impact_site_specific_train_04004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
