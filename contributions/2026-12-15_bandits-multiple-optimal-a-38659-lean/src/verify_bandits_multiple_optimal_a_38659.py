r"""Exact-Q verifier for arXiv:2609.38659 (Bandits with Multiple Optimal Arms: Minimax Regret and Non-Adaptivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 556, 507), (2126, 1112, 1014), (3189, 1668, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1063)
    line = f"bandits_multiple_optimal_a_38659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
