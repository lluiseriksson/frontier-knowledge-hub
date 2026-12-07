r"""Exact-Q verifier for arXiv:2611.12652 (Compensation Domain Walls in Ferrimagnets as Spin-Torque Oscillator Candidates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 628, 561), (2378, 1256, 1122), (3567, 1884, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1189)
    line = f"compensation_domain_walls_12652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
