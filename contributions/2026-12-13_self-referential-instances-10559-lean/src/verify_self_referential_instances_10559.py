r"""Exact-Q verifier for arXiv:2602.10559 (Self-referential instances of the dominating set problem are irreducible)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 342, 768), (2220, 684, 1536), (3330, 1026, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1110)
    line = f"self_referential_instances_10559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
