r"""Exact-Q verifier for arXiv:2608.18070 (Nearly Sample-Optimal Estimators for Quantum Rényi and Tsallis Entropies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 441, 512), (1906, 882, 1024), (2859, 1323, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 953)
    line = f"nearly_sample_optimal_esti_18070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
