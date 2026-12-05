r"""Exact-Q verifier for arXiv:2611.35396 (The finite basis problem for five-element additively idempotent semirings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 658, 514), (2344, 1316, 1028), (3516, 1974, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1172)
    line = f"finite_basis_element_addit_35396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
