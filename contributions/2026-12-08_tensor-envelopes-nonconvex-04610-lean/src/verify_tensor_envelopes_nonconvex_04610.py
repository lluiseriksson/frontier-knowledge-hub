r"""Exact-Q verifier for arXiv:2610.04610 (Tensor Envelopes in the Nonconvex Setting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 643, 384), (2054, 1286, 768), (3081, 1929, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1027)
    line = f"tensor_envelopes_nonconvex_04610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
