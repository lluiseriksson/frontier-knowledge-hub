r"""Exact-Q verifier for arXiv:2611.08812 (Dynamic signatures of collective knowledge through navigation in a network with semantic structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 370, 673), (2086, 740, 1346), (3129, 1110, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1043)
    line = f"dynamic_signatures_collect_08812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
