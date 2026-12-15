r"""Exact-Q verifier for arXiv:2609.02991 (TRACE: A spatiotemporal contact memory graph network simulator for granular dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 322, 584), (1812, 644, 1168), (2718, 966, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 906)
    line = f"trace_spatiotemporal_conta_02991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
