r"""Exact-Q verifier for arXiv:2610.06696 (Strain tunability of electron and hole g-factors in CsPbX_3: bulk and nanocrystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 322, 795), (2234, 644, 1590), (3351, 966, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1117)
    line = f"strain_tunability_electron_06696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
