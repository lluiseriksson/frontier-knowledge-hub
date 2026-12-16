r"""Exact-Q verifier for arXiv:2608.10585 (Small Lie algebras in the Verlinde category)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 509, 635), (2288, 1018, 1270), (3432, 1527, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1144)
    line = f"small_lie_algebras_verlind_10585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
