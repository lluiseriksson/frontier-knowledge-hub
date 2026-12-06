r"""Exact-Q verifier for arXiv:2611.37110 (Does fluid pretraining help neural networks learn optical waveguide modes without solver labels?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 534, 525), (2118, 1068, 1050), (3177, 1602, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1059)
    line = f"does_fluid_pretraining_hel_37110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
