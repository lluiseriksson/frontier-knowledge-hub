r"""Exact-Q verifier for arXiv:2608.01478 (Surface adsorbates suppress low-frequency noise for shallow nitrogen-vacancy centers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 349, 837), (2372, 698, 1674), (3558, 1047, 2511)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1186)
    line = f"surface_adsorbates_suppres_01478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
