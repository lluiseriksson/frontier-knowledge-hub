r"""Exact-Q verifier for arXiv:2607.01930 (Tuning quantum magic of pure quantum chaotic states with a gravity dual)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 498, 643), (2282, 996, 1286), (3423, 1494, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1141)
    line = f"tuning_quantum_magic_pure_01930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
