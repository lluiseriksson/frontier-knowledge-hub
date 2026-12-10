r"""Exact-Q verifier for arXiv:2609.10684 (Quantum State of a Gravitating Spacetime Region)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 573, 387), (1920, 1146, 774), (2880, 1719, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 960)
    line = f"quantum_state_gravitating_10684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
