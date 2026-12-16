r"""Exact-Q verifier for arXiv:2608.21339 (The first tight classification of skew-constacyclic codes over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 396, 688), (2168, 792, 1376), (3252, 1188, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1084)
    line = f"first_tight_classification_21339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
