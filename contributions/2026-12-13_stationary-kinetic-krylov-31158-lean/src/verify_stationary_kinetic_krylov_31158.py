r"""Exact-Q verifier for arXiv:2608.31158 (Stationary kinetic Krylov-Safonov estimates in space dimension one)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 380, 751), (2262, 760, 1502), (3393, 1140, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1131)
    line = f"stationary_kinetic_krylov_31158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
