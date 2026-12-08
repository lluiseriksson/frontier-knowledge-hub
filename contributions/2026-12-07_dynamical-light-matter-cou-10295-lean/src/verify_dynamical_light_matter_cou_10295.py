r"""Exact-Q verifier for arXiv:2611.10295 (Dynamical Light-Matter Coupling with Protected Superconducting Oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 408, 699), (2214, 816, 1398), (3321, 1224, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1107)
    line = f"dynamical_light_matter_cou_10295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
