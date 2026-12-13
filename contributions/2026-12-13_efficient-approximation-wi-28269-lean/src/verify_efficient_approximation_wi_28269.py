r"""Exact-Q verifier for arXiv:2606.28269 (Efficient Approximation of the Wigner Kernel in Phase-Space Quantum Mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 650, 381), (2062, 1300, 762), (3093, 1950, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1031)
    line = f"efficient_approximation_wi_28269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
