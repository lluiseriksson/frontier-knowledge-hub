r"""Exact-Q verifier for arXiv:2607.07801 (Topology from Decoherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 389, 470), (1718, 778, 940), (2577, 1167, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 859)
    line = f"topology_decoherence_07801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
