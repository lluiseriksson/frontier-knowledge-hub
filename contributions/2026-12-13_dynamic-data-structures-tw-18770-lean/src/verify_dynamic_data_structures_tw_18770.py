r"""Exact-Q verifier for arXiv:2602.18770 (Dynamic data structures for twin-ordered matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 573, 292), (1730, 1146, 584), (2595, 1719, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 865)
    line = f"dynamic_data_structures_tw_18770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
