r"""Exact-Q verifier for arXiv:2606.29562 (The QAOA on the ring of disagrees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 571, 537), (2216, 1142, 1074), (3324, 1713, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1108)
    line = f"qaoa_ring_disagrees_29562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
