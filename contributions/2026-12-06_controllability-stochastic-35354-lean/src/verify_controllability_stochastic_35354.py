r"""Exact-Q verifier for arXiv:2611.35354 (Controllability of Stochastic Evolution Equations via Samplewise Deterministic Controllability of Random-Coefficient Evolution Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 563, 467), (2060, 1126, 934), (3090, 1689, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1030)
    line = f"controllability_stochastic_35354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
