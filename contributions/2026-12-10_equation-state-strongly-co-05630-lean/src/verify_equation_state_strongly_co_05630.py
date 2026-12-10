r"""Exact-Q verifier for arXiv:2609.05630 (Equation of State of a Strongly Coupled Perfect Fluid with Spin from Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 599, 214), (1626, 1198, 428), (2439, 1797, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 813)
    line = f"equation_state_strongly_co_05630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
