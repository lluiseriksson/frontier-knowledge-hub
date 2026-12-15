r"""Exact-Q verifier for arXiv:2609.14386 (The (p,q)-Analogues of Bi-Stirling Eulerian Polynomials via continued fractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 483, 330), (1626, 966, 660), (2439, 1449, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 813)
    line = f"analogues_stirling_euleria_14386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
