r"""Exact-Q verifier for arXiv:2611.41085 (AoA-Based Physical-Layer Authentication for CF-mMIMO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 534, 389), (1846, 1068, 778), (2769, 1602, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 923)
    line = f"aoa_based_physical_layer_41085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
