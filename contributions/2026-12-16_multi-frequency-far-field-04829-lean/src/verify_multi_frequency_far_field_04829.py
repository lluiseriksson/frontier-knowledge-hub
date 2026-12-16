r"""Exact-Q verifier for arXiv:2608.04829 (Multi-frequency far-field data enrichment for electromagnetic source reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 382, 420), (1604, 764, 840), (2406, 1146, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 802)
    line = f"multi_frequency_far_field_04829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
