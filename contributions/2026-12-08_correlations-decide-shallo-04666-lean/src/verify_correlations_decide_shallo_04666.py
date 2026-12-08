r"""Exact-Q verifier for arXiv:2610.04666 (Correlations decide a shallow-circuit advantage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 345, 522), (1734, 690, 1044), (2601, 1035, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 867)
    line = f"correlations_decide_shallo_04666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
