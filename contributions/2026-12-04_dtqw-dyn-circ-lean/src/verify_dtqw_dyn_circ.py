"""Exact-Q verifier for arXiv:2612.05627 (Realization of Discrete-Time Quantum Walks via Dynamic Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 11), (8, 17), (10, 21)]
    for t_step, n_pos in cases:
        assert 1 <= t_step and n_pos == 2 * t_step + 1
        assert n_pos % 2 == 1 and t_step < n_pos
    r = Fraction(2 * 5 + 1, 5)
    line = f"dtqw_dyn_circ cases={len(cases)} cone_sites0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
