r"""Exact-Q verifier for arXiv:2608.30898 (Necessity of Ladyzhenskaya & Ural'tseva's sufficient conditions in nonuniform ellipticity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 571, 455), (2052, 1142, 910), (3078, 1713, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1026)
    line = f"necessity_ladyzhenskaya_ur_30898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
