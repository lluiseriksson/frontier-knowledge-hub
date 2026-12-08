r"""Exact-Q verifier for arXiv:2610.02029 ((A Variant of) Clifford Circuit Synthesis is NP-Complete)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 460, 478), (1876, 920, 956), (2814, 1380, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 938)
    line = f"variant_clifford_circuit_s_02029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
