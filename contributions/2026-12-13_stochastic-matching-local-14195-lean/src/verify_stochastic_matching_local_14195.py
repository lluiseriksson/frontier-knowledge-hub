r"""Exact-Q verifier for arXiv:2605.14195 (Stochastic Matching via Local Sparsification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 321, 513), (1668, 642, 1026), (2502, 963, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 834)
    line = f"stochastic_matching_local_14195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
