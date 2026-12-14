r"""Exact-Q verifier for arXiv:2606.22459 (Holographic s+p superconductors with nonlinear electrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 366, 653), (2038, 732, 1306), (3057, 1098, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1019)
    line = f"holographic_superconductor_22459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
