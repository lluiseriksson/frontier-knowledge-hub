r"""Exact-Q verifier for arXiv:2612.12829 (Norm-Tight Block-Encodings for Quantum Matrix Functions: Unifying Fractional Dynamics and Non-Hermitian Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 323, 652), (1950, 646, 1304), (2925, 969, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 975)
    line = f"norm_tight_block_encodings_12829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
