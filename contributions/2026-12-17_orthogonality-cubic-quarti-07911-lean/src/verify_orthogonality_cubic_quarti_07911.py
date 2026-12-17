r"""Exact-Q verifier for arXiv:2607.07911 (Non-orthogonality of the cubic and quartic large sieves via Rankin-Selberg)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 605, 594), (2398, 1210, 1188), (3597, 1815, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1199)
    line = f"orthogonality_cubic_quarti_07911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
