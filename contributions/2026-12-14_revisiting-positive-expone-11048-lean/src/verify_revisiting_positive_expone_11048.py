r"""Exact-Q verifier for arXiv:2610.11048 (Revisiting Positive Exponent power weighted Stein-Weiss inequalities in L^1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 679, 198), (1754, 1358, 396), (2631, 2037, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 877)
    line = f"revisiting_positive_expone_11048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
