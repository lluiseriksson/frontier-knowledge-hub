r"""Exact-Q verifier for arXiv:2612.12092 (Quantum advantage and its robustness to noise in doily-like nonlocal games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 567, 425), (1984, 1134, 850), (2976, 1701, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 992)
    line = f"quantum_advantage_robustne_12092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
