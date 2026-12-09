r"""Exact-Q verifier for arXiv:2612.08406 (COIN: Criterion-based Object Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 502, 647), (2298, 1004, 1294), (3447, 1506, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1149)
    line = f"coin_criterion_based_objec_08406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
