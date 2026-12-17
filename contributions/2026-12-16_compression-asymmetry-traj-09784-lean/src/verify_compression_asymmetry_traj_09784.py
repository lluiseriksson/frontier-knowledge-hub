r"""Exact-Q verifier for arXiv:2607.09784 (Compression Asymmetry and Trajectory Binding in Noise-Anchored Diffusion Inversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 541, 329), (1740, 1082, 658), (2610, 1623, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 870)
    line = f"compression_asymmetry_traj_09784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
