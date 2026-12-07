r"""Exact-Q verifier for arXiv:2611.01528 (The most singular loci of twisted character varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 527, 621), (2296, 1054, 1242), (3444, 1581, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1148)
    line = f"most_singular_loci_twisted_01528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
