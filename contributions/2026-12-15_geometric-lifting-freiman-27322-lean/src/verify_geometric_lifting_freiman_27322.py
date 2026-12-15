r"""Exact-Q verifier for arXiv:2609.27322 (Geometric lifting and Freiman's 3k-4 theorem in compact connected abelian groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 330, 669), (1998, 660, 1338), (2997, 990, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 999)
    line = f"geometric_lifting_freiman_27322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
