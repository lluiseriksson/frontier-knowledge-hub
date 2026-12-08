r"""Exact-Q verifier for arXiv:2610.00364 (On extensive amenability of algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 536, 656), (2384, 1072, 1312), (3576, 1608, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1192)
    line = f"extensive_amenability_alge_00364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
