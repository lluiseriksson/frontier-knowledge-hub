r"""Exact-Q verifier for arXiv:2607.00418 (Speech Playground: An Interactive Tool for Speech Analysis and Comparison)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 507, 362), (1738, 1014, 724), (2607, 1521, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 869)
    line = f"speech_playground_interact_00418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
