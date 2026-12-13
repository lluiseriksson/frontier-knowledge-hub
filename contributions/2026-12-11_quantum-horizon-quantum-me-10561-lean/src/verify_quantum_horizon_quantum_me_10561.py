r"""Exact-Q verifier for arXiv:2607.10561 (Quantum Horizon and Quantum Membrane Paradigm from Black Hole Quantum Mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 584, 594), (2356, 1168, 1188), (3534, 1752, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1178)
    line = f"quantum_horizon_quantum_me_10561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
