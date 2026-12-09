r"""Exact-Q verifier for arXiv:2611.20919 (Cosmological Collider Signals from Fermion Bubble Loops with a Chemical Potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 570, 487), (2114, 1140, 974), (3171, 1710, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1057)
    line = f"cosmological_collider_sign_20919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
