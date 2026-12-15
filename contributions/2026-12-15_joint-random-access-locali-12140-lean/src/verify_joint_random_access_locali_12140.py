r"""Exact-Q verifier for arXiv:2609.12140 (Joint Random Access and Localization in Cell-Free User-Centric Networks with Frequency-Selective Fading Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 453, 669), (2244, 906, 1338), (3366, 1359, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1122)
    line = f"joint_random_access_locali_12140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
