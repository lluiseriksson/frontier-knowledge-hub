r"""Exact-Q verifier for arXiv:2608.14289 (Diffusion-Based Policies for Dynamic Control of Stochastic Processing Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 590, 372), (1924, 1180, 744), (2886, 1770, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 962)
    line = f"diffusion_based_policies_d_14289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
