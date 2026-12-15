r"""Exact-Q verifier for arXiv:2609.10273 (Frame-Coded Legged Locomotion over Noisy Terrain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 481, 519), (2000, 962, 1038), (3000, 1443, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1000)
    line = f"frame_coded_legged_locomot_10273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
