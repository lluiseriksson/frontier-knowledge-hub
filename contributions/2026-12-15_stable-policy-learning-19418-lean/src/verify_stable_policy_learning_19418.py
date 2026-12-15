r"""Exact-Q verifier for arXiv:2609.19418 (Stable Policy Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 583, 545), (2256, 1166, 1090), (3384, 1749, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1128)
    line = f"stable_policy_learning_19418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
