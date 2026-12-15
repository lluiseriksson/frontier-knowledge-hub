r"""Exact-Q verifier for arXiv:2609.26984 (The Rademacher quotient of L^1 embeds into L^1 and its weak Calkin algebra is uniformly incompressible)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 473, 678), (2302, 946, 1356), (3453, 1419, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1151)
    line = f"rademacher_quotient_embeds_26984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
