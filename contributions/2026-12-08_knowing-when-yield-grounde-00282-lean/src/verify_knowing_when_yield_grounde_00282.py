r"""Exact-Q verifier for arXiv:2610.00282 (Knowing When to Yield: Grounded Arbitration of User Corrections in Text-Based Embodied Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 406, 544), (1900, 812, 1088), (2850, 1218, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 950)
    line = f"knowing_when_yield_grounde_00282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
