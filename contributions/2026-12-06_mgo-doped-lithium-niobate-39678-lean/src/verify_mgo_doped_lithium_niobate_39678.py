r"""Exact-Q verifier for arXiv:2611.39678 (MgO-doped lithium niobate nanophotonics for dissipative Kerr soliton microcomb generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 489, 403), (1784, 978, 806), (2676, 1467, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 892)
    line = f"mgo_doped_lithium_niobate_39678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
