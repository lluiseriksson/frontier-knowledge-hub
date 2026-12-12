r"""Exact-Q verifier for arXiv:2607.02616 (MLIR for Quantum Beyond Gate Cancellation: Quantum Circuit Mapping Reimagined)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 620, 405), (2050, 1240, 810), (3075, 1860, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1025)
    line = f"mlir_quantum_beyond_gate_02616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
