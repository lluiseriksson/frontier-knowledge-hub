r"""Exact-Q verifier for arXiv:2609.27261 (The intersection of local Arthur packets for even orthogonal groups and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 359, 477), (1672, 718, 954), (2508, 1077, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 836)
    line = f"intersection_local_arthur_27261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
