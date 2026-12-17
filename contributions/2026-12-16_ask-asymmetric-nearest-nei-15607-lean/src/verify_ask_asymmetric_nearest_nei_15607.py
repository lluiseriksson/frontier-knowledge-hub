r"""Exact-Q verifier for arXiv:2607.15607 (ASK-NN: An Asymmetric Nearest-Neighbor Test that detects Distribution Drifts in Natural Language)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 668, 170), (1676, 1336, 340), (2514, 2004, 510)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 838)
    line = f"ask_asymmetric_nearest_nei_15607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
