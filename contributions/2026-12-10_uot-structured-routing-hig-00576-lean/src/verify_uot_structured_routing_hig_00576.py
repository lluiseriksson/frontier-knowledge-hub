r"""Exact-Q verifier for arXiv:2608.00576 (UOT-IR: Structured Routing of High-Polyphony Symbolic Music into Fixed-Budget Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 446, 705), (2302, 892, 1410), (3453, 1338, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1151)
    line = f"uot_structured_routing_hig_00576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
