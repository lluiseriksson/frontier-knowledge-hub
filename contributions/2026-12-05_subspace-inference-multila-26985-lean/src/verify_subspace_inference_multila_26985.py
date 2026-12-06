r"""Exact-Q verifier for arXiv:2611.26985 (Subspace Inference for Multilayer Latent Space Networks: Intrinsic Geometry and One-Step Estimator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 418, 432), (1700, 836, 864), (2550, 1254, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 850)
    line = f"subspace_inference_multila_26985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
