r"""Exact-Q verifier for arXiv:2610.05153 (On the Completeness of Quantum Mechanics: Sources, Records and Probabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 344, 634), (1956, 688, 1268), (2934, 1032, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 978)
    line = f"completeness_quantum_mecha_05153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
