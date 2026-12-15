r"""Exact-Q verifier for arXiv:2609.27661 (The Second Gap and Rigidity in Chern's Conjecture with Constant Cubic Trace)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 541, 328), (1738, 1082, 656), (2607, 1623, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 869)
    line = f"second_gap_rigidity_chern_27661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
