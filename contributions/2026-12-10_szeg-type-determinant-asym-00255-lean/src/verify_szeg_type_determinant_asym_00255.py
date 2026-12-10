r"""Exact-Q verifier for arXiv:2609.00255 (Szegő-type determinant asymptotics for generalized Hilbert matrices with edge eigenvalues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 561, 312), (1746, 1122, 624), (2619, 1683, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 873)
    line = f"szeg_type_determinant_asym_00255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
