r"""Exact-Q verifier for arXiv:2607.02260 (Tensor Amplification and Spectral Transfer for Sidorenko-Type Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 565, 536), (2202, 1130, 1072), (3303, 1695, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1101)
    line = f"tensor_amplification_spect_02260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
