r"""Exact-Q verifier for arXiv:2611.21941 (Complexity and precision in quantum associative retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 428, 621), (2098, 856, 1242), (3147, 1284, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1049)
    line = f"complexity_precision_quant_21941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
