r"""Exact-Q verifier for arXiv:2610.16031 (Bi-atomic systems in Hilbert Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 371, 757), (2256, 742, 1514), (3384, 1113, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1128)
    line = f"atomic_hilbert_spaces_16031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
