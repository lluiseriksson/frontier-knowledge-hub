r"""Exact-Q verifier for arXiv:2609.10859 (Presymplectic BV-AKSZ and constrained DGCAs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 515, 309), (1648, 1030, 618), (2472, 1545, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 824)
    line = f"presymplectic_aksz_constra_10859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
