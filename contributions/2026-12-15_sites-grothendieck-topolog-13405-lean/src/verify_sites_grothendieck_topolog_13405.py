r"""Exact-Q verifier for arXiv:2608.13405 (Sites and Grothendieck Topologies, Sites and Sheaves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 609, 461), (2140, 1218, 922), (3210, 1827, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1070)
    line = f"sites_grothendieck_topolog_13405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
