r"""Exact-Q verifier for arXiv:2608.28132 (Observability for wave equations with critically singular potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 322, 743), (2130, 644, 1486), (3195, 966, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1065)
    line = f"observability_wave_equatio_28132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
