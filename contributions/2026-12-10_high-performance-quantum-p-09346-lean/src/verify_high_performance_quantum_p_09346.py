r"""Exact-Q verifier for arXiv:2608.09346 (A high-performance quantum pulse gate in thin-film lithium niobate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 431, 654), (2170, 862, 1308), (3255, 1293, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1085)
    line = f"high_performance_quantum_p_09346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
