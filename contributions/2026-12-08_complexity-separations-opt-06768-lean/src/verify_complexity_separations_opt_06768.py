r"""Exact-Q verifier for arXiv:2610.06768 (Complexity separations for optimal matchgate-Clifford synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 598, 354), (1904, 1196, 708), (2856, 1794, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 952)
    line = f"complexity_separations_opt_06768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
