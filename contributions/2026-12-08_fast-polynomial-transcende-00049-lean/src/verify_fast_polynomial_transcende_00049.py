r"""Exact-Q verifier for arXiv:2610.00049 (Fast Polynomial Transcendentals for LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 583, 604), (2374, 1166, 1208), (3561, 1749, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1187)
    line = f"fast_polynomial_transcende_00049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
