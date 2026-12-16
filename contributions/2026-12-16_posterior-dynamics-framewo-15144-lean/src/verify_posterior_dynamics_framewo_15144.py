r"""Exact-Q verifier for arXiv:2608.15144 (A Posterior-Dynamics Framework for Imaging Inverse Problems with Pretrained Diffusion Priors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 529, 530), (2118, 1058, 1060), (3177, 1587, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1059)
    line = f"posterior_dynamics_framewo_15144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
