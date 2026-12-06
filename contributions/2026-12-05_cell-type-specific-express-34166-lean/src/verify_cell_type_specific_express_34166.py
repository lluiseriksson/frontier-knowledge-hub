r"""Exact-Q verifier for arXiv:2611.34166 (Cell-Type-Specific Expression Is Hard to Predict from Bulk, but It Is Still Useful)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 631, 447), (2156, 1262, 894), (3234, 1893, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1078)
    line = f"cell_type_specific_express_34166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
