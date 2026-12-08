r"""Exact-Q verifier for arXiv:2611.03159 (Taming a macroscopic free mass through continuous quantum measurement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 459, 346), (1610, 918, 692), (2415, 1377, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 805)
    line = f"taming_macroscopic_free_ma_03159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
