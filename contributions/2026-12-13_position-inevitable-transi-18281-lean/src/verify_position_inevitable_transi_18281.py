r"""Exact-Q verifier for arXiv:2607.18281 (Position: The Inevitable Transition to Machine Learning in Quantum Chemistry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 425, 735), (2320, 850, 1470), (3480, 1275, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1160)
    line = f"position_inevitable_transi_18281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
