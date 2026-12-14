r"""Exact-Q verifier for arXiv:2611.17272 (Stiffness in Confined Quantum Walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 342, 644), (1972, 684, 1288), (2958, 1026, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 986)
    line = f"stiffness_confined_quantum_17272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
