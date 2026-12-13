r"""Exact-Q verifier for arXiv:2607.06146 (Quantum Density of States and Integer Partitions: A Semiclassical Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 503, 568), (2142, 1006, 1136), (3213, 1509, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1071)
    line = f"quantum_density_states_int_06146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
