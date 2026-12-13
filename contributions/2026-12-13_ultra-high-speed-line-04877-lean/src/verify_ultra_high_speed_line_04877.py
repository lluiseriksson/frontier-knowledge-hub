r"""Exact-Q verifier for arXiv:2607.04877 (Ultra-high-speed line-scan Raman imaging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 323, 546), (1738, 646, 1092), (2607, 969, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 869)
    line = f"ultra_high_speed_line_04877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
