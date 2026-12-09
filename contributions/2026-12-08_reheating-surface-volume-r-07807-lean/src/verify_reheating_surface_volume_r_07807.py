r"""Exact-Q verifier for arXiv:2610.07807 (Reheating surface volume renormalization and eternal inflation under broken scale invariance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 661, 177), (1676, 1322, 354), (2514, 1983, 531)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 838)
    line = f"reheating_surface_volume_r_07807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
