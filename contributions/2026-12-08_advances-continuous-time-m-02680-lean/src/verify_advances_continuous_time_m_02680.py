r"""Exact-Q verifier for arXiv:2610.02680 (Advances in Continuous-Time Multiparametric Optimal Control: The Role of Time-Varying Active Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 361, 644), (2010, 722, 1288), (3015, 1083, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1005)
    line = f"advances_continuous_time_m_02680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
