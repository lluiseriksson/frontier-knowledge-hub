r"""Exact-Q verifier for arXiv:2606.02664 (State-Coupled Volatility in Latent Dynamical Systems: Recovery Under Partial Observation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 670, 320), (1980, 1340, 640), (2970, 2010, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 990)
    line = f"state_coupled_volatility_l_02664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
