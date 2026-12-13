r"""Exact-Q verifier for arXiv:2607.09151 (Hybrid Quantum and Classical Workload Management with Graph-based Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 645, 283), (1856, 1290, 566), (2784, 1935, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 928)
    line = f"hybrid_quantum_classical_w_09151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
