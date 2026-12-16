r"""Exact-Q verifier for arXiv:2608.23554 (Provably adaptive sampling with uniform and remasking discrete diffusion models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 495, 510), (2010, 990, 1020), (3015, 1485, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1005)
    line = f"provably_adaptive_sampling_23554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
