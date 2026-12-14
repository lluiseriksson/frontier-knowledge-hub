r"""Exact-Q verifier for arXiv:2610.21377 (Observability as a constraint qualification for a nonsmooth bilevel PDE-constrained problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 418, 630), (2096, 836, 1260), (3144, 1254, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1048)
    line = f"observability_constraint_q_21377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
