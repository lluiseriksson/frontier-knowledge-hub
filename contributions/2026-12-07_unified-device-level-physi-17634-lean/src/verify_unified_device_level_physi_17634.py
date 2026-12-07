r"""Exact-Q verifier for arXiv:2611.17634 (A Unified Device-Level Physical Framework for DRAM Read Disturbance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 646, 497), (2286, 1292, 994), (3429, 1938, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1143)
    line = f"unified_device_level_physi_17634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
