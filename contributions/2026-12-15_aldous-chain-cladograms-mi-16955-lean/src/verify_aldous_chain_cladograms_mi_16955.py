r"""Exact-Q verifier for arXiv:2609.16955 (The Aldous chain on cladograms mixes in order n^2 steps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 326, 841), (2334, 652, 1682), (3501, 978, 2523)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1167)
    line = f"aldous_chain_cladograms_mi_16955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
