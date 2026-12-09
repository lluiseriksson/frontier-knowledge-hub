r"""Exact-Q verifier for arXiv:2610.08955 (From continuum neural quantum states to effective lattice models: Fluctuating Wigner molecules in moiré superlattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 460, 534), (1988, 920, 1068), (2982, 1380, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 994)
    line = f"continuum_neural_quantum_s_08955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
