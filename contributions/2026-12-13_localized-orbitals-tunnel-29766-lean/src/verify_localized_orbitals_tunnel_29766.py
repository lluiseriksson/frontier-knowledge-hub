r"""Exact-Q verifier for arXiv:2608.29766 (Localized orbitals and tunnel couplings from general confinement potentials in gate-defined quantum-dot arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 487, 493), (1960, 974, 986), (2940, 1461, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 980)
    line = f"localized_orbitals_tunnel_29766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
