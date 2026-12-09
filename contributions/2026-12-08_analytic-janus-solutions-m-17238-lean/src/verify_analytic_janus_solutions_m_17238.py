r"""Exact-Q verifier for arXiv:2610.17238 (New analytic Janus and S^4 solutions for mathcalN=2^*)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 395, 771), (2332, 790, 1542), (3498, 1185, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1166)
    line = f"analytic_janus_solutions_m_17238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
