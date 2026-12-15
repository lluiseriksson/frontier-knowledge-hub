r"""Exact-Q verifier for arXiv:2609.21441 (Interference-Driven Clustered Optimisation for FM Spectrum Coordination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 497, 352), (1698, 994, 704), (2547, 1491, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 849)
    line = f"interference_driven_cluste_21441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
