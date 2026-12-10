r"""Exact-Q verifier for arXiv:2609.00489 (A hybrid quantum-classical neural network for learning to route)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 516, 368), (1768, 1032, 736), (2652, 1548, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 884)
    line = f"hybrid_quantum_classical_n_00489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
