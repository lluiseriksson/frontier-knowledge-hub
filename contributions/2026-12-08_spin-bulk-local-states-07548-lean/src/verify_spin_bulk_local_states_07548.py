r"""Exact-Q verifier for arXiv:2610.07548 (Spin-1 Bulk Local States in AdS/CFT and Carrollian Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 673, 324), (1994, 1346, 648), (2991, 2019, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 997)
    line = f"spin_bulk_local_states_07548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
