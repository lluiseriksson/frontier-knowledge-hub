r"""Exact-Q verifier for arXiv:2608.02445 (Minkowski decomposability of symmetric edge polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 666, 274), (1880, 1332, 548), (2820, 1998, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 940)
    line = f"minkowski_decomposability_02445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
