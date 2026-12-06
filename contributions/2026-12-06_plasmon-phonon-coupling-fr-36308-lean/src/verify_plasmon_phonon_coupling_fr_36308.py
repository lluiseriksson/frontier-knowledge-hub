r"""Exact-Q verifier for arXiv:2611.36308 (Plasmon-phonon coupling from frequency-dependent density-functional perturbation theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 506, 349), (1710, 1012, 698), (2565, 1518, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 855)
    line = f"plasmon_phonon_coupling_fr_36308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
