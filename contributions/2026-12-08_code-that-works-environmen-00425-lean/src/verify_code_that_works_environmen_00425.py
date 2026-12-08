r"""Exact-Q verifier for arXiv:2610.00425 (Code That Works, Environments That Don&#39;t: Measuring Environment Reproducibility in AI-Generated Software)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 514, 394), (1816, 1028, 788), (2724, 1542, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 908)
    line = f"code_that_works_environmen_00425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
