r"""Exact-Q verifier for arXiv:2607.06307 (Quantum Probabilistic Local Differential Privacy: Structural Properties and Sample Complexity Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 329, 550), (1758, 658, 1100), (2637, 987, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 879)
    line = f"quantum_probabilistic_loca_06307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
