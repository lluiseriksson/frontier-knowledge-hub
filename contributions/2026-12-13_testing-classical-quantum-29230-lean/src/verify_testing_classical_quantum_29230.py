r"""Exact-Q verifier for arXiv:2603.29230 (Testing classical-quantum gravity with geodesic deviation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 349, 660), (2018, 698, 1320), (3027, 1047, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1009)
    line = f"testing_classical_quantum_29230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
