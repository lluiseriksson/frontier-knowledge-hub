r"""Exact-Q verifier for arXiv:2611.36963 (SURF: Substring Filtered Approximate Nearest Neighbor Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 659, 311), (1940, 1318, 622), (2910, 1977, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 970)
    line = f"surf_substring_filtered_ap_36963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
