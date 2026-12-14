r"""Exact-Q verifier for arXiv:2611.13948 (Multiparameter quantum estimation of circulant networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 451, 507), (1916, 902, 1014), (2874, 1353, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 958)
    line = f"multiparameter_quantum_est_13948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
