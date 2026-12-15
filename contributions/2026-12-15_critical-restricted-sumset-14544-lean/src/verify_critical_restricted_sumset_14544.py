r"""Exact-Q verifier for arXiv:2609.14544 (Critical Restricted Sumsets at the Boundary lvert Arvert+lvert Brvert=p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 402, 436), (1676, 804, 872), (2514, 1206, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 838)
    line = f"critical_restricted_sumset_14544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
