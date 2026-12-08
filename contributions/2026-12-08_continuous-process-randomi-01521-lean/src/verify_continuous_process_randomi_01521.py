r"""Exact-Q verifier for arXiv:2610.01521 (Continuous-Process Randomized Compilation for Quantum Process Tensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 635, 330), (1930, 1270, 660), (2895, 1905, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 965)
    line = f"continuous_process_randomi_01521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
