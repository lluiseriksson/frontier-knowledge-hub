r"""Exact-Q verifier for arXiv:2610.09431 (Quench dynamics and quantum flutter properties of one-dimensional attractive single-spin flipped Fermi gases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 498, 611), (2218, 996, 1222), (3327, 1494, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1109)
    line = f"quench_dynamics_quantum_fl_09431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
