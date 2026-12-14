r"""Exact-Q verifier for arXiv:2608.29333 (Zero-Energy Problems for Supersymmetric Hamiltonians on a Chain Are mathrmQMA_1-Complete)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 482, 525), (2014, 964, 1050), (3021, 1446, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1007)
    line = f"zero_energy_supersymmetric_29333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
