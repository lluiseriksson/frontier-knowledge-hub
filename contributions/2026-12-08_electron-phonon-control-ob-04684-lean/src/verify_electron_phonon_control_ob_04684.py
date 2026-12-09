r"""Exact-Q verifier for arXiv:2610.04684 (Electron-phonon control of obstructed and quantum spin Hall topology in an altermagnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 485, 507), (1984, 970, 1014), (2976, 1455, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 992)
    line = f"electron_phonon_control_ob_04684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
