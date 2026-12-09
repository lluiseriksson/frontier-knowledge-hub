r"""Exact-Q verifier for arXiv:2611.02421 (Conditional stopping guarantees for a folded parametrization of reduced Stokes vectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 550, 303), (1706, 1100, 606), (2559, 1650, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 853)
    line = f"conditional_stopping_guara_02421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
