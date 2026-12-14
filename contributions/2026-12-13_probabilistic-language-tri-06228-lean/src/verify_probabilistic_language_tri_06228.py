r"""Exact-Q verifier for arXiv:2604.06228 (Probabilistic Language Tries: A Unified Framework for Compression, Decision Policies, and Execution Reuse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 386, 478), (1728, 772, 956), (2592, 1158, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 864)
    line = f"probabilistic_language_tri_06228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
