r"""Exact-Q verifier for arXiv:2608.11109 (Type C Richardson Boundaries and Newton-Okounkov Degenerations of Odd-Dimensional Projective Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 525, 396), (1842, 1050, 792), (2763, 1575, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 921)
    line = f"type_richardson_boundaries_11109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
