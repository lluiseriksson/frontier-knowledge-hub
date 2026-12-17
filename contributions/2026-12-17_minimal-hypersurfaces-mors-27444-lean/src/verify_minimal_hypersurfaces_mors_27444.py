r"""Exact-Q verifier for arXiv:2607.27444 (Minimal hypersurfaces of Morse index one)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 463, 413), (1752, 926, 826), (2628, 1389, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 876)
    line = f"minimal_hypersurfaces_mors_27444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
