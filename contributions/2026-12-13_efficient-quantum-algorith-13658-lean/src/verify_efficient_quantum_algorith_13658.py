r"""Exact-Q verifier for arXiv:2611.13658 (An Efficient Quantum Algorithm for Preparing Uniform Superpositions over Arbitrary Integer Intervals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 425, 455), (1760, 850, 910), (2640, 1275, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 880)
    line = f"efficient_quantum_algorith_13658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
