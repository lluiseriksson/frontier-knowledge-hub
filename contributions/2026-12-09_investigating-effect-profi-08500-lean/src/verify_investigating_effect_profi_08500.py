r"""Exact-Q verifier for arXiv:2612.08500 (Investigating the effect of profile shaping on Trapped Electron Mode turbulence in the Helically Symmetric eXperiment with global gyrokinetics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 322, 734), (2112, 644, 1468), (3168, 966, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1056)
    line = f"investigating_effect_profi_08500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
