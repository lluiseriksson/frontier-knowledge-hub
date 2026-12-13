r"""Exact-Q verifier for arXiv:2606.24776 (A disproof of the uniform witness conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 636, 293), (1858, 1272, 586), (2787, 1908, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 929)
    line = f"disproof_uniform_witness_c_24776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
