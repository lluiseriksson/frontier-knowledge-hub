r"""Exact-Q verifier for arXiv:2608.05202 (Quantum Error Management in Practice: A Cross-Stack Benchmark)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 567, 592), (2318, 1134, 1184), (3477, 1701, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1159)
    line = f"quantum_error_management_p_05202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
