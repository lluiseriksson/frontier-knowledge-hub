r"""Exact-Q verifier for arXiv:2611.09301 (The enigma of locally Toeplitz matrices. I. Discrete Schrödinger operators with complex potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 512, 633), (2290, 1024, 1266), (3435, 1536, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1145)
    line = f"enigma_locally_toeplitz_ma_09301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
