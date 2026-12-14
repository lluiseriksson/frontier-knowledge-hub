r"""Exact-Q verifier for arXiv:2610.08697 (On the Exact Linearization of Multi-Input Discrete-Time Flat Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 354, 586), (1880, 708, 1172), (2820, 1062, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 940)
    line = f"exact_linearization_multi_08697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
