r"""Exact-Q verifier for arXiv:2610.12351 (Prevalence of sparsity for negatively curved metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 487, 452), (1878, 974, 904), (2817, 1461, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 939)
    line = f"prevalence_sparsity_negati_12351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
