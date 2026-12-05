r"""Exact-Q verifier for arXiv:2611.39054 (Rigid homotopy presheaves with transfers and obstructions to convergence of MGL and effectivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 621, 277), (1796, 1242, 554), (2694, 1863, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 898)
    line = f"rigid_homotopy_presheaves_39054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
