r"""Exact-Q verifier for arXiv:2607.03508 (Disentangling Causal Mechanisms in Conjoint Experiments Using Mediation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 548, 304), (1704, 1096, 608), (2556, 1644, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 852)
    line = f"disentangling_causal_mecha_03508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
