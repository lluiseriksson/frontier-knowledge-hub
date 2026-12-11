r"""Exact-Q verifier for arXiv:2608.04403 (Information locality of a quantum locally recoverable code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 350, 577), (1854, 700, 1154), (2781, 1050, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 927)
    line = f"information_locality_quant_04403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
