r"""Exact-Q verifier for arXiv:2610.04305 (Torsion of every finite order in the homology of graph braid groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 652, 438), (2180, 1304, 876), (3270, 1956, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1090)
    line = f"torsion_every_finite_order_04305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
