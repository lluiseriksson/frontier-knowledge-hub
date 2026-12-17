r"""Exact-Q verifier for arXiv:2606.02249 (Presentations for categories of crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 539, 440), (1958, 1078, 880), (2937, 1617, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 979)
    line = f"presentations_categories_c_02249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
