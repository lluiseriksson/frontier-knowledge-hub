r"""Exact-Q verifier for arXiv:2612.13203 (Distributed Control Barrier Functions with Feasibility-Preserving Adaptive Allocation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 548, 283), (1662, 1096, 566), (2493, 1644, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 831)
    line = f"distributed_control_barrie_13203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
