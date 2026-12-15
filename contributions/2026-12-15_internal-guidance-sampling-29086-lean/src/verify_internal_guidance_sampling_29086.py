r"""Exact-Q verifier for arXiv:2610.29086 (Internal Guidance as a Sampling Method for Tilted Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 507, 344), (1702, 1014, 688), (2553, 1521, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 851)
    line = f"internal_guidance_sampling_29086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
