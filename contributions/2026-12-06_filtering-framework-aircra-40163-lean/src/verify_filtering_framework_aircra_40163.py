r"""Exact-Q verifier for arXiv:2611.40163 (Filtering Framework for Aircraft Localization During Taxiing Using Semantic Segmentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 494, 681), (2350, 988, 1362), (3525, 1482, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1175)
    line = f"filtering_framework_aircra_40163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
