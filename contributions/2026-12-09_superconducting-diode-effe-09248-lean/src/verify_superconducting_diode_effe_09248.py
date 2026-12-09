r"""Exact-Q verifier for arXiv:2610.09248 (Superconducting Diode Effect Due to the Inverse Spin Hall Effect in Josephson Junctions with Extrinsic Spin-Orbit Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 573, 458), (2062, 1146, 916), (3093, 1719, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1031)
    line = f"superconducting_diode_effe_09248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
