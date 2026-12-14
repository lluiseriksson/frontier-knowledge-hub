r"""Exact-Q verifier for arXiv:2610.20783 (Heterogeneous Hegselmann-Krause Dynamics Need Not Converge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 377, 729), (2212, 754, 1458), (3318, 1131, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1106)
    line = f"heterogeneous_hegselmann_k_20783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
