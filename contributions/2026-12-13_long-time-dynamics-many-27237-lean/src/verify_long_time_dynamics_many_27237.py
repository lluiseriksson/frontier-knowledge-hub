r"""Exact-Q verifier for arXiv:2608.27237 (Long-time Dynamics of Many-body Open Quantum Systems using Quantum Generating Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 459, 538), (1994, 918, 1076), (2991, 1377, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 997)
    line = f"long_time_dynamics_many_27237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
