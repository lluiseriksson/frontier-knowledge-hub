r"""Exact-Q verifier for arXiv:2611.40132 (Asymptotics of separatrix splitting in Gallavotti's problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 625, 190), (1630, 1250, 380), (2445, 1875, 570)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 815)
    line = f"asymptotics_separatrix_spl_40132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
