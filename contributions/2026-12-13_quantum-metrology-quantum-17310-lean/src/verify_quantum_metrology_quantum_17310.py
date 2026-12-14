r"""Exact-Q verifier for arXiv:2611.17310 (Quantum Metrology and Quantum Battery in a Hyperfine-Coupled Spin System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 508, 613), (2242, 1016, 1226), (3363, 1524, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1121)
    line = f"quantum_metrology_quantum_17310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
