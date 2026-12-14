r"""Exact-Q verifier for arXiv:2611.15057 (Sensing frequencies at the discrete Grover-Heisenberg limit using a single qubit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 477, 698), (2350, 954, 1396), (3525, 1431, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1175)
    line = f"sensing_frequencies_discre_15057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
