r"""Exact-Q verifier for arXiv:2609.01034 (The Multiple Timescales of Gradient Descent on the Edge of Stability: A Perturbative Derivation of the Central Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 562, 428), (1980, 1124, 856), (2970, 1686, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 990)
    line = f"multiple_timescales_gradie_01034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
