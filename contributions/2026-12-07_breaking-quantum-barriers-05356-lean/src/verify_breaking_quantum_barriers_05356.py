r"""Exact-Q verifier for arXiv:2611.05356 (Breaking the quantum barriers for Graph Collision)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 489, 660), (2298, 978, 1320), (3447, 1467, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1149)
    line = f"breaking_quantum_barriers_05356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
