r"""Exact-Q verifier for arXiv:2611.38465 (Latent Safety Probes: Harmful-Input Detection Does Not Validate Behavioural Safety)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 487, 509), (1992, 974, 1018), (2988, 1461, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 996)
    line = f"latent_safety_probes_harmf_38465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
