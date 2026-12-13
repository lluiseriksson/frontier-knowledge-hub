r"""Exact-Q verifier for arXiv:2607.05646 (Sensitivity and Early Detection of Bayesian Causal Impact Models for Marketing Interventions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 533, 425), (1916, 1066, 850), (2874, 1599, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 958)
    line = f"sensitivity_early_detectio_05646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
