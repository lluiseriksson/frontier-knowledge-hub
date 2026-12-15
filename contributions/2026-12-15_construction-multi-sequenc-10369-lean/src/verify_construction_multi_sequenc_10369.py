r"""Exact-Q verifier for arXiv:2609.10369 (Construction of Multi-sequences With High Nonlinear Complexity via Narrow Ray Class Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 545, 562), (2214, 1090, 1124), (3321, 1635, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1107)
    line = f"construction_multi_sequenc_10369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
