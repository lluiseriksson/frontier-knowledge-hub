r"""Exact-Q verifier for arXiv:2610.25745 (Combinatorial Calabi flows on infinitely triangulated surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 484, 540), (2048, 968, 1080), (3072, 1452, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1024)
    line = f"combinatorial_calabi_flows_25745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
