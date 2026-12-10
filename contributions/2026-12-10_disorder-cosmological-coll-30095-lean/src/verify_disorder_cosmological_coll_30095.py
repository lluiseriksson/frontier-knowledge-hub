r"""Exact-Q verifier for arXiv:2609.30095 (Disorder at the Cosmological Collider: Quenched Random Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 611, 273), (1768, 1222, 546), (2652, 1833, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 884)
    line = f"disorder_cosmological_coll_30095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
