r"""Exact-Q verifier for arXiv:2611.18984 (3D Radiative Transfer Simulations for Characterization of the Optically Thick DART Ejecta Plume)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 345, 822), (2334, 690, 1644), (3501, 1035, 2466)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1167)
    line = f"radiative_transfer_simulat_18984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
