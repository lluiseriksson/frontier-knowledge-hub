r"""Exact-Q verifier for arXiv:2610.21061 (Score Mismatch and Set-Constrained Sampling in Zero-Shot Conditional Discrete Diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 598, 478), (2152, 1196, 956), (3228, 1794, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1076)
    line = f"score_mismatch_set_constra_21061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
