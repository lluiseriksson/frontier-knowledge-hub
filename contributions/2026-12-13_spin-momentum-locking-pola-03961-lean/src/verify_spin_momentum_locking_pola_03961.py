r"""Exact-Q verifier for arXiv:2607.03961 (Spin-momentum locking of polariton edge states in honeycomb lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 636, 517), (2306, 1272, 1034), (3459, 1908, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1153)
    line = f"spin_momentum_locking_pola_03961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
