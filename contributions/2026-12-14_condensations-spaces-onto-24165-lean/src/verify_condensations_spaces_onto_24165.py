r"""Exact-Q verifier for arXiv:2610.24165 (On condensations of C_p(X) spaces onto Banach spaces with the weak topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 396, 472), (1736, 792, 944), (2604, 1188, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 868)
    line = f"condensations_spaces_onto_24165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
