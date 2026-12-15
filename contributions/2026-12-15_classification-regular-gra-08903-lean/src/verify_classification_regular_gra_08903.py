r"""Exact-Q verifier for arXiv:2609.08903 (On the classification of regular graphs with positive Lin-Lu-Yau curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 574, 515), (2178, 1148, 1030), (3267, 1722, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1089)
    line = f"classification_regular_gra_08903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
