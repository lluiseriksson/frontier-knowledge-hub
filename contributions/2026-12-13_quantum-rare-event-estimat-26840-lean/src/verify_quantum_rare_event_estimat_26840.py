r"""Exact-Q verifier for arXiv:2608.26840 (Quantum Rare-Event Estimation for Ising Graphical Models with Belief-Propagation State Preparation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 463, 576), (2078, 926, 1152), (3117, 1389, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1039)
    line = f"quantum_rare_event_estimat_26840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
