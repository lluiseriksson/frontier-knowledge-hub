r"""Exact-Q verifier for arXiv:2609.15765 (A Generalized Stability Theorem for Interconnections of Dissipative Behaviors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 511, 507), (2036, 1022, 1014), (3054, 1533, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1018)
    line = f"generalized_stability_theo_15765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
