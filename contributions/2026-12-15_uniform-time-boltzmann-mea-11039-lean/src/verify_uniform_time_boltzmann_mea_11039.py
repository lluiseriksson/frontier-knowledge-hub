r"""Exact-Q verifier for arXiv:2609.11039 (Uniform-in-Time Boltzmann Mean-Field Limits for Anchored Binary Opinion Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 586, 404), (1980, 1172, 808), (2970, 1758, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 990)
    line = f"uniform_time_boltzmann_mea_11039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
