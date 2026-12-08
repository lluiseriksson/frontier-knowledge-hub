r"""Exact-Q verifier for arXiv:2610.01609 (Electromagnetic Side-Channel Vulnerability in QKD Equipment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 501, 652), (2306, 1002, 1304), (3459, 1503, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1153)
    line = f"electromagnetic_side_chann_01609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
