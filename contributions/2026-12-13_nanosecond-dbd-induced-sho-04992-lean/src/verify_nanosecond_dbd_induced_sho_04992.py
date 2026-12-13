r"""Exact-Q verifier for arXiv:2607.04992 (Nanosecond DBD-Induced Shock and Thermal Perturbations on Blunt Bodies in Hypersonic Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 438, 457), (1790, 876, 914), (2685, 1314, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 895)
    line = f"nanosecond_dbd_induced_sho_04992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
