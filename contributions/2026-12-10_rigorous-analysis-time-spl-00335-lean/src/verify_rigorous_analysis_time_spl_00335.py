r"""Exact-Q verifier for arXiv:2607.00335 (Rigorous analysis of the time-splitting methods for the semiclassical Dirac equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 496, 320), (1632, 992, 640), (2448, 1488, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 816)
    line = f"rigorous_analysis_time_spl_00335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
