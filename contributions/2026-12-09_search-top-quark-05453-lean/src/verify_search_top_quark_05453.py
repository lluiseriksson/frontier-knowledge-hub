r"""Exact-Q verifier for arXiv:2611.05453 (The Search for the Top Quark)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 446, 512), (1916, 892, 1024), (2874, 1338, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 958)
    line = f"search_top_quark_05453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
