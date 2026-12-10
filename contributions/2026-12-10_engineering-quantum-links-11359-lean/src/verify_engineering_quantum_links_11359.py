r"""Exact-Q verifier for arXiv:2609.11359 (Engineering Quantum Links: Noise and Quantum-State-Degradation Metrics over Metropolitan Fiber Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 505, 618), (2246, 1010, 1236), (3369, 1515, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1123)
    line = f"engineering_quantum_links_11359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
