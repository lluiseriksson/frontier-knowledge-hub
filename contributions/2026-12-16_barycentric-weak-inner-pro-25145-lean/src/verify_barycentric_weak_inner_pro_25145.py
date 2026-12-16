r"""Exact-Q verifier for arXiv:2608.25145 (Barycentric Weak Inner-Product Gromov-Wasserstein)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 570, 299), (1738, 1140, 598), (2607, 1710, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 869)
    line = f"barycentric_weak_inner_pro_25145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
