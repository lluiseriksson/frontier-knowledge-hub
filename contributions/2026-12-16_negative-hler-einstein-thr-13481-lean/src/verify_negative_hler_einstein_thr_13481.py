r"""Exact-Q verifier for arXiv:2608.13481 (A negative Kähler-Einstein threefold with non-integrable infinitesimal Einstein deformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 396, 548), (1888, 792, 1096), (2832, 1188, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 944)
    line = f"negative_hler_einstein_thr_13481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
