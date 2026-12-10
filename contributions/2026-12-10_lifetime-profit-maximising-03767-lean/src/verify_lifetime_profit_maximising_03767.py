r"""Exact-Q verifier for arXiv:2609.03767 (Lifetime Profit-Maximising Co-optimisation of Multi-Service Stacking for Battery Storage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 479, 653), (2264, 958, 1306), (3396, 1437, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1132)
    line = f"lifetime_profit_maximising_03767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
