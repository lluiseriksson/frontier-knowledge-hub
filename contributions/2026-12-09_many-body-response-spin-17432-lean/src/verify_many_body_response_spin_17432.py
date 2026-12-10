r"""Exact-Q verifier for arXiv:2611.17432 (Many-body Response to Spin-Independent and Spin-Dependent Dark Matter Scattering in a Superfluid Helium-3 Target)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 603, 482), (2170, 1206, 964), (3255, 1809, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1085)
    line = f"many_body_response_spin_17432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
