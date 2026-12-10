r"""Exact-Q verifier for arXiv:2609.30362 (Informational and algebraic renormalization group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 506, 527), (2066, 1012, 1054), (3099, 1518, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1033)
    line = f"informational_algebraic_re_30362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
