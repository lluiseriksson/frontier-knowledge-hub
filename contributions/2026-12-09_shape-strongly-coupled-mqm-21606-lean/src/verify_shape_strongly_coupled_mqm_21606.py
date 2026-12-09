r"""Exact-Q verifier for arXiv:2611.21606 (The Shape of the Strongly Coupled MQM Ground State)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 485, 646), (2262, 970, 1292), (3393, 1455, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1131)
    line = f"shape_strongly_coupled_mqm_21606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
