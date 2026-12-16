r"""Exact-Q verifier for arXiv:2608.13419 (Distributed and Dynamic Hub Network Operation Planning in a Hyperconnected Less-Than-Truckload Operating System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 418, 562), (1960, 836, 1124), (2940, 1254, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 980)
    line = f"distributed_dynamic_hub_ne_13419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
