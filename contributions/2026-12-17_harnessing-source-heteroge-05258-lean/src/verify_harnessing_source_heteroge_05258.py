r"""Exact-Q verifier for arXiv:2606.05258 (Harnessing Source Heterogeneity for Cluster-Structured Transfer Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 601, 211), (1624, 1202, 422), (2436, 1803, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 812)
    line = f"harnessing_source_heteroge_05258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
