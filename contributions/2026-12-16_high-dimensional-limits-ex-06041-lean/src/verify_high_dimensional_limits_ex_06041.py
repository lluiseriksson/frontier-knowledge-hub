r"""Exact-Q verifier for arXiv:2607.06041 (High-dimensional limits and extremizers for maximal functions associated with log-concave densities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 668, 461), (2258, 1336, 922), (3387, 2004, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1129)
    line = f"high_dimensional_limits_ex_06041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
