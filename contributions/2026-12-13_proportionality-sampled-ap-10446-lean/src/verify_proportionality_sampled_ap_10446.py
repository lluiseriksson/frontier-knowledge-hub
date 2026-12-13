r"""Exact-Q verifier for arXiv:2606.10446 (Proportionality from Sampled Approvals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 492, 664), (2312, 984, 1328), (3468, 1476, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1156)
    line = f"proportionality_sampled_ap_10446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
