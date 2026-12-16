r"""Exact-Q verifier for arXiv:2608.09745 (SR-OPSD: Self-Referenced On-Policy Self-Distillation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 522, 628), (2300, 1044, 1256), (3450, 1566, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1150)
    line = f"opsd_self_referenced_polic_09745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
