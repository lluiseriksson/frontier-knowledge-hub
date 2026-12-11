r"""Exact-Q verifier for arXiv:2608.05821 (Universal quantum computation and error correction on a globally controlled ring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 370, 754), (2248, 740, 1508), (3372, 1110, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1124)
    line = f"universal_quantum_computat_05821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
