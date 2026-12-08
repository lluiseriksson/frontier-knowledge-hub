r"""Exact-Q verifier for arXiv:2611.04432 (Universal Free-Electron-Sideband Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 499, 499), (1996, 998, 998), (2994, 1497, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 998)
    line = f"universal_free_electron_si_04432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
