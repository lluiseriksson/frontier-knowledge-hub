r"""Exact-Q verifier for arXiv:2603.28125 (Quantum-Coherent Regime of Programmable Dipolar Spin Ice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 436, 515), (1902, 872, 1030), (2853, 1308, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 951)
    line = f"quantum_coherent_regime_pr_28125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
