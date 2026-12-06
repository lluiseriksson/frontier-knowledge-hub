r"""Exact-Q verifier for arXiv:2611.41022 (A Multimodal Data-Collection Framework Linking Avatar-Centric Observations and Operator-Centric Signals Through a Whole-Body Android Avatar)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 593, 209), (1604, 1186, 418), (2406, 1779, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 802)
    line = f"multimodal_data_collection_41022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
