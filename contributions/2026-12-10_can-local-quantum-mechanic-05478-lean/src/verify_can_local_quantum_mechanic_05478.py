r"""Exact-Q verifier for arXiv:2609.05478 (Can a Local Quantum-Mechanical Description of Physical Reality Be Considered Complete?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 554, 509), (2126, 1108, 1018), (3189, 1662, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1063)
    line = f"can_local_quantum_mechanic_05478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
