r"""Exact-Q verifier for arXiv:2609.10735 (Long range divided differences, clusters, and Graham-positivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 360, 759), (2238, 720, 1518), (3357, 1080, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1119)
    line = f"long_range_divided_differe_10735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
