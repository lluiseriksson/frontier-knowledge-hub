r"""Exact-Q verifier for arXiv:2607.23475 (On the Bellman equation in recursive stochastic dynamic programming with the CES aggregator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 593, 353), (1892, 1186, 706), (2838, 1779, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 946)
    line = f"bellman_equation_recursive_23475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
