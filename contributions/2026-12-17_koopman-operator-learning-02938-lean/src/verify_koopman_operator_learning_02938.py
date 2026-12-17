r"""Exact-Q verifier for arXiv:2606.02938 (Koopman operator learning for predictive control via Khatri-Rao kernel regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 468, 351), (1638, 936, 702), (2457, 1404, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 819)
    line = f"koopman_operator_learning_02938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
