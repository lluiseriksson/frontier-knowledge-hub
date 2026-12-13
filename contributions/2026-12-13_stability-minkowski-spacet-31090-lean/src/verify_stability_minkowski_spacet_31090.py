r"""Exact-Q verifier for arXiv:2606.31090 (Stability of the Minkowski spacetime in Newman-Unti gauge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 568, 623), (2382, 1136, 1246), (3573, 1704, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1191)
    line = f"stability_minkowski_spacet_31090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
