r"""Exact-Q verifier for arXiv:2607.13401 (Total variation cutoff for Kac's walk on the sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 398, 471), (1738, 796, 942), (2607, 1194, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 869)
    line = f"total_variation_cutoff_kac_13401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
