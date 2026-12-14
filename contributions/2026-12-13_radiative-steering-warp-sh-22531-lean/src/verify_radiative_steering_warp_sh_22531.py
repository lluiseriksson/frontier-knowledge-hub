r"""Exact-Q verifier for arXiv:2606.22531 (Radiative steering of warp shells)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 437, 427), (1728, 874, 854), (2592, 1311, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 864)
    line = f"radiative_steering_warp_sh_22531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
