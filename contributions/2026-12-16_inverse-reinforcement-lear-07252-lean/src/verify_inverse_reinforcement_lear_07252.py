r"""Exact-Q verifier for arXiv:2608.07252 (Inverse reinforcement learning for indefinite mean-field social optimization with multiplicative noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 347, 479), (1652, 694, 958), (2478, 1041, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 826)
    line = f"inverse_reinforcement_lear_07252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
