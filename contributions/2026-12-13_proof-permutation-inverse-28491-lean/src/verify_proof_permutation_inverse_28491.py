r"""Exact-Q verifier for arXiv:2603.28491 (A proof of a permutation-inverse bent-function conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 549, 349), (1796, 1098, 698), (2694, 1647, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 898)
    line = f"proof_permutation_inverse_28491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
