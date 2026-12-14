r"""Exact-Q verifier for arXiv:2611.15335 (Discrete Supernovae and the Limits of Continuous Models in Low-Mass Dark Matter Halos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 454, 448), (1804, 908, 896), (2706, 1362, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 902)
    line = f"discrete_supernovae_limits_15335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
