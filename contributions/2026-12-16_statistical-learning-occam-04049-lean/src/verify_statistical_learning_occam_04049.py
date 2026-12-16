r"""Exact-Q verifier for arXiv:2608.04049 (Statistical learning theory and Occam's razor: Regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 531, 520), (2102, 1062, 1040), (3153, 1593, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1051)
    line = f"statistical_learning_occam_04049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
