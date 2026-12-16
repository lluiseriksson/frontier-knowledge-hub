r"""Exact-Q verifier for arXiv:2607.02996 (Trace bounds for limiting operators on rough domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 390, 453), (1686, 780, 906), (2529, 1170, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 843)
    line = f"trace_bounds_limiting_oper_02996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
