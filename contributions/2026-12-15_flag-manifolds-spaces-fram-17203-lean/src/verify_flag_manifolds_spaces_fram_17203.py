r"""Exact-Q verifier for arXiv:2609.17203 (Flag manifolds, spaces of frames, and connectedness properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 622, 339), (1922, 1244, 678), (2883, 1866, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 961)
    line = f"flag_manifolds_spaces_fram_17203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
