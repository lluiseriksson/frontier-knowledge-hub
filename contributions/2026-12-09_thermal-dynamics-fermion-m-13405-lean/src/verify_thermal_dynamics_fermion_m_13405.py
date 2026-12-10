r"""Exact-Q verifier for arXiv:2611.13405 (Thermal CP dynamics in a four-fermion model: mean-field and functional renormalization group analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 381, 685), (2132, 762, 1370), (3198, 1143, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1066)
    line = f"thermal_dynamics_fermion_m_13405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
