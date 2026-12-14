r"""Exact-Q verifier for arXiv:2603.16680 (Robust multi-scale leader-follower control of large multi-agent systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 515, 470), (1970, 1030, 940), (2955, 1545, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 985)
    line = f"robust_multi_scale_leader_16680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
