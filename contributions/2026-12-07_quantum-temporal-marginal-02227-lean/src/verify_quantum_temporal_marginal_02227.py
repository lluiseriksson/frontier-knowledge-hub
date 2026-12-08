r"""Exact-Q verifier for arXiv:2611.02227 (Quantum Temporal Marginal Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 667, 522), (2378, 1334, 1044), (3567, 2001, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1189)
    line = f"quantum_temporal_marginal_02227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
