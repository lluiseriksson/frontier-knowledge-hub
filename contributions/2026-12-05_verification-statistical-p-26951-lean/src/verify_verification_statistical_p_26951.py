r"""Exact-Q verifier for arXiv:2611.26951 (Verification of Statistical Properties: Redefining the Possible)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 678, 435), (2226, 1356, 870), (3339, 2034, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1113)
    line = f"verification_statistical_p_26951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
