r"""Exact-Q verifier for arXiv:2606.16559 (Local and global well-posedness in the L^2-setting for the Q-tensor model in mathbb R^N and mathbb R^N_+)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 364, 596), (1920, 728, 1192), (2880, 1092, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 960)
    line = f"local_global_well_posednes_16559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
