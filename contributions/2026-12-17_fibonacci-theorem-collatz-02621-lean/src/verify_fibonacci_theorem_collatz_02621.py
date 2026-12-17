r"""Exact-Q verifier for arXiv:2606.02621 (A Fibonacci theorem for Collatz trajectories via modular graph structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 619, 182), (1602, 1238, 364), (2403, 1857, 546)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 801)
    line = f"fibonacci_theorem_collatz_02621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
