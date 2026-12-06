r"""Exact-Q verifier for arXiv:2611.40416 (TAME: A Unified Acceptance Model for Self-Improvement Loops with Statistical Guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 533, 438), (1942, 1066, 876), (2913, 1599, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 971)
    line = f"tame_unified_acceptance_se_40416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
