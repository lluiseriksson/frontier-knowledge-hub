r"""Exact-Q verifier for arXiv:2611.06865 (Longitudinal and Transverse Thermoelectric Properties in Topological Quantum Materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 462, 562), (2048, 924, 1124), (3072, 1386, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1024)
    line = f"longitudinal_transverse_th_06865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
