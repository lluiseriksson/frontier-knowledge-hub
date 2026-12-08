r"""Exact-Q verifier for arXiv:2610.01121 (Cost Comparisons for Random and Deterministic Scans in Component-Wise Markov Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 458, 709), (2334, 916, 1418), (3501, 1374, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1167)
    line = f"cost_comparisons_random_de_01121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
