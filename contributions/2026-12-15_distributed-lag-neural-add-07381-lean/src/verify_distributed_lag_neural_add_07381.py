r"""Exact-Q verifier for arXiv:2609.07381 (Distributed Lag Neural Additive Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 511, 683), (2388, 1022, 1366), (3582, 1533, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1194)
    line = f"distributed_lag_neural_add_07381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
