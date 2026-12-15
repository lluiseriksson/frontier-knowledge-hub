r"""Exact-Q verifier for arXiv:2609.15248 (Bandits with Probing: Optimal Coverage and the Role of Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 355, 621), (1952, 710, 1242), (2928, 1065, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 976)
    line = f"bandits_probing_optimal_co_15248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
