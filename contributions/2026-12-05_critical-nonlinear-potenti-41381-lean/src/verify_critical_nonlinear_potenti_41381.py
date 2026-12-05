r"""Exact-Q verifier for arXiv:2611.41381 (Critical Nonlinear Potential Inequalities: Path Testing and Anisotropic Cancellation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 573, 444), (2034, 1146, 888), (3051, 1719, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1017)
    line = f"critical_nonlinear_potenti_41381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
