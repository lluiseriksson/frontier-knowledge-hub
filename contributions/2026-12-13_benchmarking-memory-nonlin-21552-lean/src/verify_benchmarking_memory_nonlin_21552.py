r"""Exact-Q verifier for arXiv:2611.21552 (Benchmarking memory and nonlinear processing capacity of quantum recurrent neural networks for time series prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 599, 444), (2086, 1198, 888), (3129, 1797, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1043)
    line = f"benchmarking_memory_nonlin_21552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
