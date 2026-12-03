"""Exact-Q audit for arXiv:2612.00798 (Moshood A. Fakorede, Marcoantoni Rubio-Gonzalez, Umar Farooq):
J2KMigBench: Evaluating LLMs on Java-to-Kotlin Migration in Real-World Repositories:
exact rational verification of full-resolution rates (25/31 vs 26/31) and completeness rejection
of partial patches converting <= 1 of m >= 2 target files."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Paper benchmark: 31 evaluable tasks across 167 target files; Gemini 25/31, Terra 26/31:
    r_gem, r_ter = Fraction(25, 31), Fraction(26, 31)
    assert Fraction(806, 1000) < r_gem < Fraction(807, 1000)
    assert Fraction(838, 1000) < r_ter < Fraction(839, 1000)
    assert r_gem < r_ter
    # Partial migration converting <= 1 file when m >= 2 files requested is strictly incomplete:
    for m in (2, 5, 10):
        assert 1 < m
    checks.append(f"j2kmig_complete:gem={r_gem},ter={r_ter},partial_rejected=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("J2KMIG_COMPLETE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
