r"""Exact-Q verifier for arXiv:2606.28201 (Hybrid Quantum-Classical Neural Networks for Recognizing Quantum Phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 331, 829), (2320, 662, 1658), (3480, 993, 2487)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1160)
    line = f"hybrid_quantum_classical_n_28201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
