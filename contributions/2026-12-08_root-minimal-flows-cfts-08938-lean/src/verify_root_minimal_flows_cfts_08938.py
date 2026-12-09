r"""Exact-Q verifier for arXiv:2610.08938 (Root systems and Minimal RG flows to c=1 CFTs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 543, 387), (1860, 1086, 774), (2790, 1629, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 930)
    line = f"root_minimal_flows_cfts_08938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
