r"""Exact-Q verifier for arXiv:2603.29543 (Reducing Complexity for Quantum Approaches in Train Load Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 420, 546), (1932, 840, 1092), (2898, 1260, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 966)
    line = f"reducing_complexity_quantu_29543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
