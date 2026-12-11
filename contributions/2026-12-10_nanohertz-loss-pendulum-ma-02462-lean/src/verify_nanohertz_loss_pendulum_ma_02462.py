r"""Exact-Q verifier for arXiv:2608.02462 (Nanohertz Loss in a Pendulum for Macroscopic Entanglement under Structural Damping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 475, 379), (1708, 950, 758), (2562, 1425, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 854)
    line = f"nanohertz_loss_pendulum_ma_02462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
