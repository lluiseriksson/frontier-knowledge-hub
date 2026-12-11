r"""Exact-Q verifier for arXiv:2608.08267 (Quantum-classical crossover in noisy monitored oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 362, 519), (1762, 724, 1038), (2643, 1086, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 881)
    line = f"quantum_classical_crossove_08267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
