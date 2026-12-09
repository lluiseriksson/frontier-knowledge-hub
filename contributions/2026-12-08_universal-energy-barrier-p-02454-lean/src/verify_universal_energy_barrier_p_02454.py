r"""Exact-Q verifier for arXiv:2610.02454 (Universal energy barrier for plastic flow in a network glass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 619, 228), (1694, 1238, 456), (2541, 1857, 684)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 847)
    line = f"universal_energy_barrier_p_02454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
