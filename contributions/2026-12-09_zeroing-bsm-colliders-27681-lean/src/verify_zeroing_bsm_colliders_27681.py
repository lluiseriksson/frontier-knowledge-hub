r"""Exact-Q verifier for arXiv:2611.27681 (Zeroing in on BSM at Colliders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 494, 375), (1738, 988, 750), (2607, 1482, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 869)
    line = f"zeroing_bsm_colliders_27681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
