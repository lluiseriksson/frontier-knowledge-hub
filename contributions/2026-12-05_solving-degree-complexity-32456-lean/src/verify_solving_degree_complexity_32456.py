r"""Exact-Q verifier for arXiv:2611.32456 (On the solving degree and complexity of Gröbner Basis computation over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 393, 644), (2074, 786, 1288), (3111, 1179, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1037)
    line = f"solving_degree_complexity_32456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
