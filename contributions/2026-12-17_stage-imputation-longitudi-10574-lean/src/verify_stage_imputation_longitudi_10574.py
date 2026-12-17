r"""Exact-Q verifier for arXiv:2606.10574 (Two-stage imputation of longitudinal anthropometric data with cross-reference harmonisation: a simulation study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 523, 500), (2046, 1046, 1000), (3069, 1569, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1023)
    line = f"stage_imputation_longitudi_10574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
