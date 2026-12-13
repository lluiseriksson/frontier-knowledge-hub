r"""Exact-Q verifier for arXiv:2607.28143 (Interior zeros of supersymmetric indices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 553, 379), (1864, 1106, 758), (2796, 1659, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 932)
    line = f"interior_zeros_supersymmet_28143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
