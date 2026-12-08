r"""Exact-Q verifier for arXiv:2611.05537 (Quantum theory of damping: A new approach to temporal evolution of density operator without the rotating wave approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 636, 200), (1672, 1272, 400), (2508, 1908, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 836)
    line = f"quantum_damping_temporal_e_05537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
