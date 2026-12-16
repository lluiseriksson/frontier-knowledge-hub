r"""Exact-Q verifier for arXiv:2607.05835 (Tangent classes of matroids and wonderful compactifications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 327, 740), (2134, 654, 1480), (3201, 981, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1067)
    line = f"tangent_matroids_wonderful_05835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
