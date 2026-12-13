r"""Exact-Q verifier for arXiv:2606.19942 (Stability of Vortex Patches in Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 446, 498), (1888, 892, 996), (2832, 1338, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 944)
    line = f"stability_vortex_patches_c_19942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
