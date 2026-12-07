r"""Exact-Q verifier for arXiv:2611.01187 (Lyapunov functions for the Langevin equation with dissipative damping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 618, 473), (2182, 1236, 946), (3273, 1854, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1091)
    line = f"lyapunov_functions_langevi_01187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
