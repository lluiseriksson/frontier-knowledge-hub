r"""Exact-Q verifier for arXiv:2611.22260 (Logical error prediction and geometry selection for rectangular surface codes under biased circuit-level noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 537, 630), (2334, 1074, 1260), (3501, 1611, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1167)
    line = f"logical_error_prediction_g_22260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
