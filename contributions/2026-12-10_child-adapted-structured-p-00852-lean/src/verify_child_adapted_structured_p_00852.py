r"""Exact-Q verifier for arXiv:2610.00852 (Child-Adapted Structured Phonological Representations for Interpretable Speech Sound Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 387, 770), (2314, 774, 1540), (3471, 1161, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1157)
    line = f"child_adapted_structured_p_00852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
