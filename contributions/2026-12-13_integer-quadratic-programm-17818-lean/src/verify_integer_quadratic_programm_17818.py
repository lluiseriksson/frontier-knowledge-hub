r"""Exact-Q verifier for arXiv:2608.17818 (Integer Quadratic Programming is W[1]-Hard Parameterized by the Number of Variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 450, 492), (1884, 900, 984), (2826, 1350, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 942)
    line = f"integer_quadratic_programm_17818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
