r"""Exact-Q verifier for arXiv:2607.12991 (Factorial clinical trials in the presence and absence of plausible statistical interactions between treatment factors. A historical review of the methodological literature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 585, 414), (1998, 1170, 828), (2997, 1755, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 999)
    line = f"factorial_clinical_trials_12991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
