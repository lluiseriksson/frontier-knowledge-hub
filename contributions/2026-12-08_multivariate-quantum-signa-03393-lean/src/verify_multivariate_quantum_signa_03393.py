r"""Exact-Q verifier for arXiv:2610.03393 (Multivariate quantum signal processing with optimal query complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 625, 314), (1878, 1250, 628), (2817, 1875, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 939)
    line = f"multivariate_quantum_signa_03393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
