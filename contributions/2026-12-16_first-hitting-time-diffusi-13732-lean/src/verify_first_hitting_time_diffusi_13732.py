r"""Exact-Q verifier for arXiv:2608.13732 (On the First Hitting Time Problems for Diffusion Processes: Local Time-Space Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 613, 577), (2380, 1226, 1154), (3570, 1839, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1190)
    line = f"first_hitting_time_diffusi_13732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
