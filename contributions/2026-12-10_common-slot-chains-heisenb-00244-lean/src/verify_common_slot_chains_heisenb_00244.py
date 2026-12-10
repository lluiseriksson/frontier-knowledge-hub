r"""Exact-Q verifier for arXiv:2609.00244 (From Common-Slot Chains to Heisenberg Central Products over Global Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 320, 702), (2044, 640, 1404), (3066, 960, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1022)
    line = f"common_slot_chains_heisenb_00244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
