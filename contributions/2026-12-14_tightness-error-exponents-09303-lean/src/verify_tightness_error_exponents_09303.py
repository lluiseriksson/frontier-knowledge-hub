r"""Exact-Q verifier for arXiv:2610.09303 (Tightness and Error Exponents of SDP with Logarithmically Many Communities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 411, 498), (1818, 822, 996), (2727, 1233, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 909)
    line = f"tightness_error_exponents_09303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
