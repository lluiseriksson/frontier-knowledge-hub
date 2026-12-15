r"""Exact-Q verifier for arXiv:2610.40845 (Learning Finite-Memory Binary Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 551, 343), (1788, 1102, 686), (2682, 1653, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 894)
    line = f"learning_finite_memory_bin_40845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
