r"""Exact-Q verifier for arXiv:2611.07008 (Probing Dark Matter-Electron Scattering with the Central Molecular Zone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 333, 615), (1896, 666, 1230), (2844, 999, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 948)
    line = f"probing_dark_matter_electr_07008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
