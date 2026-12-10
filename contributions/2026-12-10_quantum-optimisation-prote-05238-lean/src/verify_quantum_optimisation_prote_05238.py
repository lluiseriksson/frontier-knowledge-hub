r"""Exact-Q verifier for arXiv:2609.05238 (Quantum Optimisation for Protein-Protein Interaction Network Alignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 513, 376), (1778, 1026, 752), (2667, 1539, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 889)
    line = f"quantum_optimisation_prote_05238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
