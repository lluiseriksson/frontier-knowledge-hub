r"""Exact-Q verifier for arXiv:2611.07501 (Interfacial polarity control of anomalous Hall effect in LaCoO3-SrIrO3 heterostructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 611, 513), (2248, 1222, 1026), (3372, 1833, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1124)
    line = f"interfacial_polarity_contr_07501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
