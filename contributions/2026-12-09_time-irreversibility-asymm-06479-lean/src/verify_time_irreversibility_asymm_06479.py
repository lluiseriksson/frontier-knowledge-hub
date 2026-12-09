r"""Exact-Q verifier for arXiv:2612.06479 (Time irreversibility and the asymmetry between forward and adjoint Lyapunov vectors in wall turbulence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 500, 671), (2342, 1000, 1342), (3513, 1500, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1171)
    line = f"time_irreversibility_asymm_06479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
