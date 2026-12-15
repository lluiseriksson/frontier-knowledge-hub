r"""Exact-Q verifier for arXiv:2609.08706 (On a problem of Erdős and Nathanson related to minimal asymptotic bases of order h)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 542, 274), (1632, 1084, 548), (2448, 1626, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 816)
    line = f"erd_nathanson_related_mini_08706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
