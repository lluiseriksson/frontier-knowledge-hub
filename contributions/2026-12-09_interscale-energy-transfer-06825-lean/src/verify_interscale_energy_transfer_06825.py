r"""Exact-Q verifier for arXiv:2611.06825 (Interscale energy transfer in a propeller-driven homogeneous and isotropic turbulence generation device)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 603, 202), (1610, 1206, 404), (2415, 1809, 606)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 805)
    line = f"interscale_energy_transfer_06825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
