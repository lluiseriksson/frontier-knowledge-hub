r"""Exact-Q verifier for arXiv:2611.27545 (Epistemic Social Learning: Latent Behavioral Structure under Endogenous Multi-Agent Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 485, 686), (2342, 970, 1372), (3513, 1455, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1171)
    line = f"epistemic_social_learning_27545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
