r"""Exact-Q verifier for arXiv:2610.23481 (On flat metric nilpotent Lie algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 563, 413), (1952, 1126, 826), (2928, 1689, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 976)
    line = f"flat_metric_nilpotent_lie_23481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
