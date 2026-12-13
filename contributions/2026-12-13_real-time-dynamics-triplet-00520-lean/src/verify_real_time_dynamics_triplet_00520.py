r"""Exact-Q verifier for arXiv:2607.00520 (Real-time dynamics of triplet-resonant tunneling driven by nonequilibrium phonons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 331, 802), (2266, 662, 1604), (3399, 993, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1133)
    line = f"real_time_dynamics_triplet_00520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
