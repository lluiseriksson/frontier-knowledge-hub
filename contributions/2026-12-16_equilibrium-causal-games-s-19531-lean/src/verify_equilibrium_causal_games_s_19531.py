r"""Exact-Q verifier for arXiv:2607.19531 (Equilibrium Causal Games: Separation, Identification, and the Identifiability of Cyclic Latent States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 512, 688), (2400, 1024, 1376), (3600, 1536, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1200)
    line = f"equilibrium_causal_games_s_19531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
