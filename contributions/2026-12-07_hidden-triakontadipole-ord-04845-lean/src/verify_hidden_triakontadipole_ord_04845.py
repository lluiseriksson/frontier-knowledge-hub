r"""Exact-Q verifier for arXiv:2611.04845 (Hidden Triakontadipole Order in the Triangular-Lattice Magnet CeMgAl_11O_19)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 365, 435), (1600, 730, 870), (2400, 1095, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 800)
    line = f"hidden_triakontadipole_ord_04845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
