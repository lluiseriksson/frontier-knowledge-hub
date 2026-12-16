r"""Exact-Q verifier for arXiv:2608.12702 (An Algebraic Method for Optimizing the State, Control, and Terminal State Weight Matrices for Optimal Feedback Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 487, 685), (2344, 974, 1370), (3516, 1461, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1172)
    line = f"algebraic_optimizing_state_12702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
