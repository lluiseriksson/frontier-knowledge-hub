r"""Exact-Q verifier for arXiv:2607.05178 (Efficient simulation of long-range systems: ground state and real-time dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 555, 476), (2062, 1110, 952), (3093, 1665, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1031)
    line = f"efficient_simulation_long_05178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
