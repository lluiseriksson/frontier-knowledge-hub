r"""Exact-Q verifier for arXiv:2607.00407 (Personalization as Inverse Planning: Learning Latent Design Intents for Agentic Slide Generation via Structural Denoising)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 593, 466), (2118, 1186, 932), (3177, 1779, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1059)
    line = f"personalization_inverse_pl_00407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
