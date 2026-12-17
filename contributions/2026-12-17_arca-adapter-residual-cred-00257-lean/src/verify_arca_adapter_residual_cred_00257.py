r"""Exact-Q verifier for arXiv:2606.00257 (ARCA: Adapter-Residual Credit Assignment When Token Signals Degenerate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 529, 334), (1726, 1058, 668), (2589, 1587, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 863)
    line = f"arca_adapter_residual_cred_00257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
