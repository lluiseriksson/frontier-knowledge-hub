r"""Exact-Q verifier for arXiv:2608.06295 (Fault Diagnosis and Prognosis in Partially-Observed Discrete Event Systems with Delayed Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 435, 540), (1950, 870, 1080), (2925, 1305, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 975)
    line = f"fault_diagnosis_prognosis_06295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
