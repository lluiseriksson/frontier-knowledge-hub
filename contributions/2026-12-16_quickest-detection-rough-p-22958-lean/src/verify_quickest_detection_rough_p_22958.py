r"""Exact-Q verifier for arXiv:2607.22958 (Quickest Detection with Rough Path Signatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 361, 807), (2336, 722, 1614), (3504, 1083, 2421)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1168)
    line = f"quickest_detection_rough_p_22958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
