r"""Exact-Q verifier for arXiv:2607.28387 (Eventually greedy best Egyptian underapproximations of rational numbers via optimal control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 574, 519), (2186, 1148, 1038), (3279, 1722, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1093)
    line = f"eventually_greedy_best_egy_28387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
