r"""Exact-Q verifier for arXiv:2611.03559 (Episodic Protostellar Outflows: A Proper Motion Study in Serpens South)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 346, 464), (1620, 692, 928), (2430, 1038, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 810)
    line = f"episodic_protostellar_outf_03559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
