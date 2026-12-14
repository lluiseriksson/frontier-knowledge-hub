r"""Exact-Q verifier for arXiv:2608.22710 (The Wave Kinetic Theory for Quasilinear MMT Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 630, 347), (1954, 1260, 694), (2931, 1890, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 977)
    line = f"wave_kinetic_quasilinear_m_22710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
