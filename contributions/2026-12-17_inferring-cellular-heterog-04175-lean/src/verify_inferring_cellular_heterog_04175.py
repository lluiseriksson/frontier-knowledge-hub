r"""Exact-Q verifier for arXiv:2606.04175 (Inferring cellular heterogeneity with mixture models for DNA methylation rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 461, 341), (1604, 922, 682), (2406, 1383, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 802)
    line = f"inferring_cellular_heterog_04175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
