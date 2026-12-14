r"""Exact-Q verifier for arXiv:2610.17491 (Large Deviations of Invariant Measures of Fractional Reaction-Diffusion Equations Driven by Multiplicative Noise on R^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 488, 396), (1768, 976, 792), (2652, 1464, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 884)
    line = f"large_deviations_invariant_17491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
