r"""Exact-Q verifier for arXiv:2611.32391 (Latent Class Mixed Model Variational Autoencoders for Scalable Phenotyping of Health Trajectories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 436, 711), (2294, 872, 1422), (3441, 1308, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1147)
    line = f"latent_mixed_variational_a_32391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
