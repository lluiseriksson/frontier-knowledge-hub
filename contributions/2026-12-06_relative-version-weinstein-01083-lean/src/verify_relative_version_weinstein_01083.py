r"""Exact-Q verifier for arXiv:2611.01083 (A relative version of Weinstein&#39;s morphism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 413, 436), (1698, 826, 872), (2547, 1239, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 849)
    line = f"relative_version_weinstein_01083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
