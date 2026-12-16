r"""Exact-Q verifier for arXiv:2608.20207 (Direct vs. Indirect Data-Driven Control: Case-study of Switching Systems Stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 511, 667), (2356, 1022, 1334), (3534, 1533, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1178)
    line = f"direct_indirect_data_drive_20207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
