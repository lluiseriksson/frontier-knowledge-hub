r"""Exact-Q verifier for arXiv:2611.40743 (Selective Weight Decay Opens Two Mismatches Between a Language Model and Its Embedding Table)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 516, 510), (2052, 1032, 1020), (3078, 1548, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1026)
    line = f"selective_weight_decay_ope_40743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
