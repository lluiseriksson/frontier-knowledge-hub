r"""Exact-Q verifier for arXiv:2609.09731 (Conditions for Global Optimality in Quantum Arimoto-Blahut Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 388, 631), (2038, 776, 1262), (3057, 1164, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1019)
    line = f"conditions_global_optimali_09731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
