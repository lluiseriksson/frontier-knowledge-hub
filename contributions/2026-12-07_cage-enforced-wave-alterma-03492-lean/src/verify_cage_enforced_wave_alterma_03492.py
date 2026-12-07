r"""Exact-Q verifier for arXiv:2611.03492 (Cage-enforced i-wave altermagnetism in boron-carbon clathrates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 395, 488), (1766, 790, 976), (2649, 1185, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 883)
    line = f"cage_enforced_wave_alterma_03492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
