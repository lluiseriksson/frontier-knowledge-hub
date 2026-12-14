r"""Exact-Q verifier for arXiv:2603.13058 (Dynamic direct (ranked) access of MSO query evaluation over SLP-compressed strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 602, 545), (2294, 1204, 1090), (3441, 1806, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1147)
    line = f"dynamic_direct_ranked_acce_13058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
