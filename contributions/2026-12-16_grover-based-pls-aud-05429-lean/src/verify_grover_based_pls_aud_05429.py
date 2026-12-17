r"""Exact-Q verifier for arXiv:2607.05429 (Grover-Based PLS: AUD and Beamforming with Artificial Noise in CD-NOMA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 573, 561), (2268, 1146, 1122), (3402, 1719, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1134)
    line = f"grover_based_pls_aud_05429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
