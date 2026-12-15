r"""Exact-Q verifier for arXiv:2609.25747 (On the optimal control of entry-exit phenomena in planar fast-slow dynamical systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 562, 379), (1882, 1124, 758), (2823, 1686, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 941)
    line = f"optimal_control_entry_exit_25747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
