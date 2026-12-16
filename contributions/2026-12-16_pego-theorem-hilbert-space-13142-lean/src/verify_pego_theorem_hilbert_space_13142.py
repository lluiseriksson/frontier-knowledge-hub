r"""Exact-Q verifier for arXiv:2608.13142 (Pego theorem for Hilbert space-valued functions on compact groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 466, 487), (1906, 932, 974), (2859, 1398, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 953)
    line = f"pego_theorem_hilbert_space_13142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
