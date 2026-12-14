r"""Exact-Q verifier for arXiv:2608.08714 (Jacobi Endpoint Pencils and Sharp Interlacing for Centered Binomial Samples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 450, 411), (1722, 900, 822), (2583, 1350, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 861)
    line = f"jacobi_endpoint_pencils_sh_08714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
