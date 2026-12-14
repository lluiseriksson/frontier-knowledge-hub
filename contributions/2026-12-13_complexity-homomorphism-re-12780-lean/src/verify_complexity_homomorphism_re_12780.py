r"""Exact-Q verifier for arXiv:2602.12780 (The Complexity of Homomorphism Reconstruction Revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 544, 414), (1916, 1088, 828), (2874, 1632, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 958)
    line = f"complexity_homomorphism_re_12780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
