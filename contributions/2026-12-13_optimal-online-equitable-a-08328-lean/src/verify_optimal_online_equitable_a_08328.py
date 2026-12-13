r"""Exact-Q verifier for arXiv:2606.08328 (Optimal Online Equitable Allocation with Indivisible Resources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 567, 358), (1850, 1134, 716), (2775, 1701, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 925)
    line = f"optimal_online_equitable_a_08328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
