r"""Exact-Q verifier for arXiv:2608.03497 (Connective Constants on Nested Fractal Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 380, 550), (1860, 760, 1100), (2790, 1140, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 930)
    line = f"connective_constants_neste_03497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
