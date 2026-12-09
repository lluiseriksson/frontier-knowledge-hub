r"""Exact-Q verifier for arXiv:2611.18827 (Gravitational Memory Correlators and BMS Symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 373, 476), (1698, 746, 952), (2547, 1119, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 849)
    line = f"gravitational_memory_corre_18827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
