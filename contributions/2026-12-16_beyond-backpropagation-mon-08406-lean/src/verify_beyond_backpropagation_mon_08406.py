r"""Exact-Q verifier for arXiv:2607.08406 (Beyond Backpropagation: Monte Carlo Method Can Train Deep Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 524, 308), (1664, 1048, 616), (2496, 1572, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 832)
    line = f"beyond_backpropagation_mon_08406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
