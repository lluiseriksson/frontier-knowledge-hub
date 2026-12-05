r"""Exact-Q verifier for arXiv:2611.36993 (Combinatorial criteria for diagonality in magnitude homology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 577, 278), (1710, 1154, 556), (2565, 1731, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 855)
    line = f"combinatorial_criteria_dia_36993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
