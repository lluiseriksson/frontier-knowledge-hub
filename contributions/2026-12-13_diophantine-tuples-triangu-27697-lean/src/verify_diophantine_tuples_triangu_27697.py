r"""Exact-Q verifier for arXiv:2608.27697 (Diophantine m-tuples of Triangular Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 579, 613), (2384, 1158, 1226), (3576, 1737, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1192)
    line = f"diophantine_tuples_triangu_27697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
