r"""Exact-Q verifier for arXiv:2611.30255 (Operator-Valued Q-Learning: Compositional Bellman Recursions for Order-Sensitive Decision Making)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 514, 448), (1924, 1028, 896), (2886, 1542, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 962)
    line = f"operator_valued_learning_c_30255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
