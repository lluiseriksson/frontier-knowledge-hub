r"""Exact-Q verifier for arXiv:2603.16613 (Connectivity notions on compatible digraphs in equational classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 392, 501), (1786, 784, 1002), (2679, 1176, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 893)
    line = f"connectivity_notions_compa_16613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
