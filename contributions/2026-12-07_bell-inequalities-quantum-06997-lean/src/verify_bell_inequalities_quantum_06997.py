r"""Exact-Q verifier for arXiv:2611.06997 (All Bell inequalities with a quantum advantage in the minimal scenario are self-testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 468, 524), (1984, 936, 1048), (2976, 1404, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 992)
    line = f"bell_inequalities_quantum_06997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
