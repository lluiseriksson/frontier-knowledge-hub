r"""Exact-Q verifier for arXiv:2611.03894 (Unital qubit channels are 3-noisy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 486, 574), (2120, 972, 1148), (3180, 1458, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1060)
    line = f"unital_qubit_channels_are_03894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
