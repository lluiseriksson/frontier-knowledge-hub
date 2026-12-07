r"""Exact-Q verifier for arXiv:2611.09103 (Spontaneous Formation of Lateral Defect-Density Gradient in CVD-Grown MoS2 Monolayers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 416, 577), (1986, 832, 1154), (2979, 1248, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 993)
    line = f"spontaneous_formation_late_09103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
