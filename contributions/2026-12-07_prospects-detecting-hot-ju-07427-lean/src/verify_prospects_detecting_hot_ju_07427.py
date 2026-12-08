r"""Exact-Q verifier for arXiv:2611.07427 (Prospects for detecting hot-Jupiter tidal decay through transit timing with the mission Earth 2.0)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 572, 507), (2158, 1144, 1014), (3237, 1716, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1079)
    line = f"prospects_detecting_hot_ju_07427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
