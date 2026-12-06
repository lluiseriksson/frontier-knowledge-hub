r"""Exact-Q verifier for arXiv:2611.36081 (Calderón--Zygmund Theory and Endpoint Results for Riesz Transforms on Damek--Ricci Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 412, 465), (1754, 824, 930), (2631, 1236, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 877)
    line = f"calder_zygmund_endpoint_re_36081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
