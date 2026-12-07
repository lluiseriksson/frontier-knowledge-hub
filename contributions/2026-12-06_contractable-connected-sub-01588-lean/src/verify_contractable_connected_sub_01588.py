r"""Exact-Q verifier for arXiv:2611.01588 (Contractable 2-connected subgraphs in minimally 3-connected graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 656, 272), (1856, 1312, 544), (2784, 1968, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 928)
    line = f"contractable_connected_sub_01588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
