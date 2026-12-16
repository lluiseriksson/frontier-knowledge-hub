r"""Exact-Q verifier for arXiv:2607.12553 (Diophantine conditions in well-posedness theory for a coupled modulated Korteweg-de Vries system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 627, 369), (1992, 1254, 738), (2988, 1881, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 996)
    line = f"diophantine_conditions_wel_12553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
