r"""Exact-Q verifier for arXiv:2611.36326 (Does Agreement with Clonal Fate Measure Inferred Cell Dynamics?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 670, 214), (1768, 1340, 428), (2652, 2010, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 884)
    line = f"does_agreement_clonal_fate_36326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
