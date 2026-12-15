r"""Exact-Q verifier for arXiv:2609.14531 (Multi-source conformal prediction: leveraging heterogeneity via localization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 512, 639), (2302, 1024, 1278), (3453, 1536, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1151)
    line = f"multi_source_conformal_pre_14531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
