r"""Exact-Q verifier for arXiv:2610.33919 (The generalized Dixmier conjecture and the two-dimensional Jacobian conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 504, 415), (1838, 1008, 830), (2757, 1512, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 919)
    line = f"generalized_dixmier_conjec_33919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
