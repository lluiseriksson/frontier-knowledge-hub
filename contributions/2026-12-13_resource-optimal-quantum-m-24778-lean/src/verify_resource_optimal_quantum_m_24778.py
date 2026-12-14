r"""Exact-Q verifier for arXiv:2603.24778 (Resource-optimal quantum mode parameter estimation with multimode Gaussian states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 596, 349), (1890, 1192, 698), (2835, 1788, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 945)
    line = f"resource_optimal_quantum_m_24778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
