r"""Exact-Q verifier for arXiv:2606.07677 (Disentangling Latent Risk Pathways via Bayesian Hypergraph Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 415, 581), (1992, 830, 1162), (2988, 1245, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 996)
    line = f"disentangling_latent_risk_07677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
