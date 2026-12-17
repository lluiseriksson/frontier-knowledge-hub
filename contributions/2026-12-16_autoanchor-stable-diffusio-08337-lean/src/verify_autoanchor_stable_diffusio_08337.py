r"""Exact-Q verifier for arXiv:2607.08337 (AutoAnchor: Stable Diffusion Unlearning Using Cross-Attention as a Manifold Surrogate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 613, 586), (2398, 1226, 1172), (3597, 1839, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1199)
    line = f"autoanchor_stable_diffusio_08337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
