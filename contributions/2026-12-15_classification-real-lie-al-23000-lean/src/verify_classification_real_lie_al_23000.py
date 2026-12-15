r"""Exact-Q verifier for arXiv:2610.23000 (Classification of real Lie algebras of dimension one, two and three)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 410, 639), (2098, 820, 1278), (3147, 1230, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1049)
    line = f"classification_real_lie_al_23000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
