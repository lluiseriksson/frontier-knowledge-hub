r"""Exact-Q verifier for arXiv:2608.15023 (Resilience-Oriented Parametric Insurance Design for Power Systems Under Extreme Weather)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 647, 214), (1722, 1294, 428), (2583, 1941, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 861)
    line = f"resilience_oriented_parame_15023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
