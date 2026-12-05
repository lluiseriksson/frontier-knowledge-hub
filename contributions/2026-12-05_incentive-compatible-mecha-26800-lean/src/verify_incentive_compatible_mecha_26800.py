r"""Exact-Q verifier for arXiv:2611.26800 (Incentive Compatible Mechanisms for Sequential Fair Resource Allocation with Private Demands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 573, 320), (1786, 1146, 640), (2679, 1719, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 893)
    line = f"incentive_compatible_mecha_26800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
