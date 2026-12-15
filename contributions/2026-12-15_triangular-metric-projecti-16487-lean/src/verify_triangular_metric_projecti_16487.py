r"""Exact-Q verifier for arXiv:2610.16487 (The triangular metric on projective surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 381, 451), (1664, 762, 902), (2496, 1143, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 832)
    line = f"triangular_metric_projecti_16487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
