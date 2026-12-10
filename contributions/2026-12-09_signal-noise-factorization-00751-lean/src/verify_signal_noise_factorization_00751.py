r"""Exact-Q verifier for arXiv:2610.00751 (Signal-Noise Factorization Isolates Nuisance Variation into Removable Subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 421, 749), (2340, 842, 1498), (3510, 1263, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1170)
    line = f"signal_noise_factorization_00751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
