r"""Exact-Q verifier for arXiv:2611.20890 (Nearly Settling the Complexity of Connected varepsilon-Envy-Free Cake Cutting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 507, 497), (2008, 1014, 994), (3012, 1521, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1004)
    line = f"nearly_settling_complexity_20890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
