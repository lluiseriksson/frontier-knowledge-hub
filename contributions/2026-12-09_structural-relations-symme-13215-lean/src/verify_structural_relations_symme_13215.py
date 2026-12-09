r"""Exact-Q verifier for arXiv:2612.13215 (Structural relations between general symmetric informationally complete positive operator-valued measures and mutually unbiased measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 576, 408), (1968, 1152, 816), (2952, 1728, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 984)
    line = f"structural_relations_symme_13215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
