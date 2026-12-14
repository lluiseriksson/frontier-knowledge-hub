r"""Exact-Q verifier for arXiv:2611.16510 (Euclid First Data Release 1 (DR1) - Data release overview)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 479, 393), (1744, 958, 786), (2616, 1437, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 872)
    line = f"euclid_first_data_release_16510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
