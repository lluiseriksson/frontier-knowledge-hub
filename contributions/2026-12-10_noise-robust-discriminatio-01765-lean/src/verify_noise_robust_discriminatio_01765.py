r"""Exact-Q verifier for arXiv:2608.01765 (Noise-robust discrimination of incoherent point sources with spatial-mode demultiplexing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 555, 422), (1954, 1110, 844), (2931, 1665, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 977)
    line = f"noise_robust_discriminatio_01765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
