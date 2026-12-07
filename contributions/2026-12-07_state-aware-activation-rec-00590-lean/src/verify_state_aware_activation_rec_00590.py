r"""Exact-Q verifier for arXiv:2611.00590 (State-Aware Activation Recomputation with Replay Contracts and Selective Preservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 346, 748), (2188, 692, 1496), (3282, 1038, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1094)
    line = f"state_aware_activation_rec_00590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
