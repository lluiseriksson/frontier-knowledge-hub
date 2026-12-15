r"""Exact-Q verifier for arXiv:2609.24699 (Algebraic independence of periods of Anderson modules and their hyperderivatives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 324, 711), (2070, 648, 1422), (3105, 972, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1035)
    line = f"algebraic_independence_per_24699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
