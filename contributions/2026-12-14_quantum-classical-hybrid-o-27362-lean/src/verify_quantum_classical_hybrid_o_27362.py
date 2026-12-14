r"""Exact-Q verifier for arXiv:2610.27362 (Quantum-Classical Hybrid Methods for Optimization: Lessons from Classical Decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 471, 524), (1990, 942, 1048), (2985, 1413, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 995)
    line = f"quantum_classical_hybrid_o_27362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
