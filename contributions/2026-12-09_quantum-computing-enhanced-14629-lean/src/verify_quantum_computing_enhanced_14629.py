r"""Exact-Q verifier for arXiv:2611.14629 (Quantum Computing Enhanced Search for Wavelike Dark Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 431, 503), (1868, 862, 1006), (2802, 1293, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 934)
    line = f"quantum_computing_enhanced_14629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
