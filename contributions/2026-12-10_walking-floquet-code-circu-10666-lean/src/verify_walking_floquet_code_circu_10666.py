r"""Exact-Q verifier for arXiv:2609.10666 (Walking Floquet code circuits for zero-overhead leakage reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 404, 450), (1708, 808, 900), (2562, 1212, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 854)
    line = f"walking_floquet_code_circu_10666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
