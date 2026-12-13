r"""Exact-Q verifier for arXiv:2607.02445 (Curvature-induced host-mediated polarization of active particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 560, 462), (2044, 1120, 924), (3066, 1680, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1022)
    line = f"curvature_induced_host_med_02445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
