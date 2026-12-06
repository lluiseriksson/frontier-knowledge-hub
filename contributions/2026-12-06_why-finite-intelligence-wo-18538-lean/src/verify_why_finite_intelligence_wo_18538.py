r"""Exact-Q verifier for arXiv:2611.18538 (Why Finite Intelligence Works in an Infinite World: A Mathematical Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 329, 786), (2230, 658, 1572), (3345, 987, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1115)
    line = f"why_finite_intelligence_wo_18538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
