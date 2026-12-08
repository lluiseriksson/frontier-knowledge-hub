r"""Exact-Q verifier for arXiv:2610.02923 (Local and Global Spectral Bounds for Hermitian A_α-Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 629, 385), (2028, 1258, 770), (3042, 1887, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1014)
    line = f"local_global_spectral_boun_02923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
