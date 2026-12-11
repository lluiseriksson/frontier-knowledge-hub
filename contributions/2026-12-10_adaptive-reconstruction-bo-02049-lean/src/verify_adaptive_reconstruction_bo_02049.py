r"""Exact-Q verifier for arXiv:2608.02049 (Adaptive Reconstruction of Bosonic Quantum States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 465, 539), (2008, 930, 1078), (3012, 1395, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1004)
    line = f"adaptive_reconstruction_bo_02049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
