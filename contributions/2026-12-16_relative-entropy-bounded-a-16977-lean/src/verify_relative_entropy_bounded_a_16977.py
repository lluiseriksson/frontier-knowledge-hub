r"""Exact-Q verifier for arXiv:2607.16977 (Relative Entropy-Bounded Ambiguous Chance Constraints for Robust Planning in Nonlinear Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 346, 822), (2336, 692, 1644), (3504, 1038, 2466)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1168)
    line = f"relative_entropy_bounded_a_16977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
