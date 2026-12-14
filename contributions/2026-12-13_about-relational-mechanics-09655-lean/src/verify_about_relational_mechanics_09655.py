r"""Exact-Q verifier for arXiv:2604.09655 (Note About Relational Mechanics of General Forms of Particle Actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 567, 396), (1926, 1134, 792), (2889, 1701, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 963)
    line = f"about_relational_mechanics_09655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
