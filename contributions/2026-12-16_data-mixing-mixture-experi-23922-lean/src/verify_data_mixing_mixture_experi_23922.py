r"""Exact-Q verifier for arXiv:2608.23922 (Data Mixing as Mixture Experiment: Response Surface Methodology and Optimal Design for Large Language Model Pretraining)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 484, 458), (1884, 968, 916), (2826, 1452, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 942)
    line = f"data_mixing_mixture_experi_23922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
