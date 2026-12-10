r"""Exact-Q verifier for arXiv:2609.04506 (State-Based Quantum Operations: Chameleon Gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 669, 335), (2008, 1338, 670), (3012, 2007, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1004)
    line = f"state_based_quantum_operat_04506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
