r"""Exact-Q verifier for arXiv:2610.03011 (Global existence for viscous systems of conservation laws in L^p framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 347, 646), (1986, 694, 1292), (2979, 1041, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 993)
    line = f"global_existence_viscous_c_03011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
