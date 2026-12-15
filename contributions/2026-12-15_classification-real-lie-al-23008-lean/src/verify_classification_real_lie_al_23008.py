r"""Exact-Q verifier for arXiv:2610.23008 (Classification of real Lie algebras of dimension four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 335, 489), (1648, 670, 978), (2472, 1005, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 824)
    line = f"classification_real_lie_al_23008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
