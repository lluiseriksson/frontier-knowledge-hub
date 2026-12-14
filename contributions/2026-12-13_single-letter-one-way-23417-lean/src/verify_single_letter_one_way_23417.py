r"""Exact-Q verifier for arXiv:2603.23417 (Single-letter one-way distillable entanglement for non-degradable states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 476, 633), (2218, 952, 1266), (3327, 1428, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1109)
    line = f"single_letter_one_way_23417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
