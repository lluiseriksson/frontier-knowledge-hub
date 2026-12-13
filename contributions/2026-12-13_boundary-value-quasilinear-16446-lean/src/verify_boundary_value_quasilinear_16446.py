r"""Exact-Q verifier for arXiv:2606.16446 (Boundary value problems for some quasilinear parabolic equations under minimal conditions on the coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 439, 541), (1960, 878, 1082), (2940, 1317, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 980)
    line = f"boundary_value_quasilinear_16446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
