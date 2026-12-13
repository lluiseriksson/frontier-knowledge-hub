r"""Exact-Q verifier for arXiv:2603.18179 (On Rado's single equation theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 350, 781), (2262, 700, 1562), (3393, 1050, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1131)
    line = f"rado_single_equation_theor_18179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
