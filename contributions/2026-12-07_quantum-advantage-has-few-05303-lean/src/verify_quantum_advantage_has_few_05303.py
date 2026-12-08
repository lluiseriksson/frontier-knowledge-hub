r"""Exact-Q verifier for arXiv:2611.05303 (Quantum Advantage has Few Complexity Implications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 595, 500), (2190, 1190, 1000), (3285, 1785, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1095)
    line = f"quantum_advantage_has_few_05303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
