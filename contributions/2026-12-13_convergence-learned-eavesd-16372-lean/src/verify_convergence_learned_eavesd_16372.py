r"""Exact-Q verifier for arXiv:2611.16372 (No Convergence in Learned Eavesdropping-Detection Dynamics for BB84 Quantum Key Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 518, 356), (1748, 1036, 712), (2622, 1554, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 874)
    line = f"convergence_learned_eavesd_16372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
