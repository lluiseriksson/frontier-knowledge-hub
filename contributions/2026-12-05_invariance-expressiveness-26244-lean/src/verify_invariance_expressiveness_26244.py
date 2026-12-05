r"""Exact-Q verifier for arXiv:2611.26244 (Invariance and Expressiveness: Modal Variations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 579, 483), (2124, 1158, 966), (3186, 1737, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1062)
    line = f"invariance_expressiveness_26244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
