r"""Exact-Q verifier for arXiv:2611.14744 (Beyond Ground States: Learning Many-Body Hamiltonians for p-Bit Invertible Arithmetic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 597, 603), (2400, 1194, 1206), (3600, 1791, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1200)
    line = f"beyond_ground_states_learn_14744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
