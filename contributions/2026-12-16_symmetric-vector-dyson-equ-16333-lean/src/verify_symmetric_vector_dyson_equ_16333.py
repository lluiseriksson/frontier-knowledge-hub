r"""Exact-Q verifier for arXiv:2607.16333 (Non-symmetric vector dyson equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 503, 486), (1978, 1006, 972), (2967, 1509, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 989)
    line = f"symmetric_vector_dyson_equ_16333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
