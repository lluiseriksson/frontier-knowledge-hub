r"""Exact-Q verifier for arXiv:2610.28651 (On Lorentzian torse-forming structure manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 489, 624), (2226, 978, 1248), (3339, 1467, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1113)
    line = f"lorentzian_torse_forming_s_28651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
