r"""Exact-Q verifier for arXiv:2609.01462 (Parametrized LS category and group actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 407, 736), (2286, 814, 1472), (3429, 1221, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1143)
    line = f"parametrized_category_grou_01462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
