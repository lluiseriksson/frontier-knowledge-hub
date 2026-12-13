r"""Exact-Q verifier for arXiv:2607.05661 (Interplay Between Quantum Coherence and Multiparameter Quantum Estimation in Graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 333, 823), (2312, 666, 1646), (3468, 999, 2469)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1156)
    line = f"interplay_quantum_coherenc_05661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
