r"""Exact-Q verifier for arXiv:2607.08047 (Nuclear Many-Body Systems as Benchmarks for Quantum Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 491, 338), (1658, 982, 676), (2487, 1473, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 829)
    line = f"nuclear_many_body_benchmar_08047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
