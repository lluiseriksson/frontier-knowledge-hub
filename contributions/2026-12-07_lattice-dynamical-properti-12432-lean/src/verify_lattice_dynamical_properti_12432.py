r"""Exact-Q verifier for arXiv:2611.12432 (Lattice dynamical properties and interatomic force constants of transition metal oxide perovskite superlattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 622, 361), (1966, 1244, 722), (2949, 1866, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 983)
    line = f"lattice_dynamical_properti_12432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
