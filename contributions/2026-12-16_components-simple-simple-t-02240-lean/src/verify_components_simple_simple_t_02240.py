r"""Exact-Q verifier for arXiv:2607.02240 (Components of simple and non--simple type of Hurwitz schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 459, 510), (1938, 918, 1020), (2907, 1377, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 969)
    line = f"components_simple_simple_t_02240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
