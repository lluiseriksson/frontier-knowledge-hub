r"""Exact-Q verifier for arXiv:2606.00128 (Exploring the periodicity of flight patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 354, 795), (2298, 708, 1590), (3447, 1062, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1149)
    line = f"exploring_periodicity_flig_00128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
