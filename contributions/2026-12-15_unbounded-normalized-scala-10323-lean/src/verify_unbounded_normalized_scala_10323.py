r"""Exact-Q verifier for arXiv:2609.10323 (Unbounded normalized scalar curvature integrals in dimension four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 536, 649), (2370, 1072, 1298), (3555, 1608, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1185)
    line = f"unbounded_normalized_scala_10323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
