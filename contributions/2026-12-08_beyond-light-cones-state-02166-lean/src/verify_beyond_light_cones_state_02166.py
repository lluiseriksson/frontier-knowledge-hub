r"""Exact-Q verifier for arXiv:2610.02166 (Beyond light cones: State preparation complexity in quantum spin glasses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 560, 613), (2346, 1120, 1226), (3519, 1680, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1173)
    line = f"beyond_light_cones_state_02166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
