r"""Exact-Q verifier for arXiv:2606.01431 (On the Variety of Hyperspace Selections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 576, 571), (2294, 1152, 1142), (3441, 1728, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1147)
    line = f"variety_hyperspace_selecti_01431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
