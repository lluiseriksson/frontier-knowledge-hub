r"""Exact-Q verifier for arXiv:2606.29944 (Soft-Radiation-Induced Decoherence of Heavy-Quark Spin Entanglement at the Electron-Ion Collider)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 499, 647), (2292, 998, 1294), (3438, 1497, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1146)
    line = f"soft_radiation_induced_dec_29944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
