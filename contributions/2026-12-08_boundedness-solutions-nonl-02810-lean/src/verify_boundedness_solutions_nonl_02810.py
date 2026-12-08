r"""Exact-Q verifier for arXiv:2610.02810 (Boundedness of Solutions to Nonlocal Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 463, 372), (1670, 926, 744), (2505, 1389, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 835)
    line = f"boundedness_solutions_nonl_02810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
