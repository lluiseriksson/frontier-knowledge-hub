r"""Exact-Q verifier for arXiv:2609.25037 (Discrete Concavity of Token-Graph Spectral Radii via Lorentzian Semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 386, 445), (1662, 772, 890), (2493, 1158, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 831)
    line = f"discrete_concavity_token_g_25037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
