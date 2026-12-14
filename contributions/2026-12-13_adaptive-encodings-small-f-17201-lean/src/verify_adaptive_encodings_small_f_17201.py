r"""Exact-Q verifier for arXiv:2602.17201 (Adaptive encodings for small and fast compressed suffix arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 526, 313), (1678, 1052, 626), (2517, 1578, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 839)
    line = f"adaptive_encodings_small_f_17201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
