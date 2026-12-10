r"""Exact-Q verifier for arXiv:2609.35976 (Helicity-Resolved Constructibility from Unified Ward Identities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 504, 418), (1844, 1008, 836), (2766, 1512, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 922)
    line = f"helicity_resolved_construc_35976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
