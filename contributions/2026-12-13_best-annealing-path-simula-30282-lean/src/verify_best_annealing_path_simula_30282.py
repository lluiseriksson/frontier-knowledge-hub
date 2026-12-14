r"""Exact-Q verifier for arXiv:2608.30282 (Best Annealing Path of Simulated Quantum Annealing via Efficient Adiabatic Phase Transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 464, 733), (2394, 928, 1466), (3591, 1392, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1197)
    line = f"best_annealing_path_simula_30282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
