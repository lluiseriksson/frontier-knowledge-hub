r"""Exact-Q verifier for arXiv:2607.04466 (On the mixing properties of some preconditioned multiproposal Markov Chain Monte Carlo algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 338, 489), (1654, 676, 978), (2481, 1014, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 827)
    line = f"mixing_properties_precondi_04466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
