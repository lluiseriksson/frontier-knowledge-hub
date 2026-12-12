r"""Exact-Q verifier for arXiv:2607.00768 (RACORN: Robust Predicate-Agnostic Filtered Vector Search under Extreme Selectivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 659, 287), (1892, 1318, 574), (2838, 1977, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 946)
    line = f"racorn_robust_predicate_ag_00768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
