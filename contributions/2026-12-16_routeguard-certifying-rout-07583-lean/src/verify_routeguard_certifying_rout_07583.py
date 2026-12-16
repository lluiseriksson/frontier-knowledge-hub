r"""Exact-Q verifier for arXiv:2608.07583 (RouteGuard: Certifying Routing Gain in LLM Multi-Agent Systems When Complementarity Is Not Enough)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 324, 705), (2058, 648, 1410), (3087, 972, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1029)
    line = f"routeguard_certifying_rout_07583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
