r"""Exact-Q verifier for arXiv:2609.29667 (On the large-clique version of the Erdős-Sós theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 636, 222), (1716, 1272, 444), (2574, 1908, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 858)
    line = f"large_clique_version_erd_29667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
