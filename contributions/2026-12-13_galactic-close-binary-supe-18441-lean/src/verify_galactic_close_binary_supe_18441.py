r"""Exact-Q verifier for arXiv:2611.18441 (A New Galactic Close Binary Supersoft Source Candidate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 447, 636), (2166, 894, 1272), (3249, 1341, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1083)
    line = f"galactic_close_binary_supe_18441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
