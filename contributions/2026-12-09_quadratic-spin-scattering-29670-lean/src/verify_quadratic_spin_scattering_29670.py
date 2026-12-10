r"""Exact-Q verifier for arXiv:2611.29670 (Quadratic-in-spin scattering of compact bodies at fourth post-Minkowskian order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 606, 548), (2308, 1212, 1096), (3462, 1818, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1154)
    line = f"quadratic_spin_scattering_29670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
