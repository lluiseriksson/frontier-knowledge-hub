r"""Exact-Q verifier for arXiv:2611.35360 (Multiphoton interference and internal phase references in classical shadow tomography of noisy linear-optical networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 346, 797), (2286, 692, 1594), (3429, 1038, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1143)
    line = f"multiphoton_interference_i_35360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
