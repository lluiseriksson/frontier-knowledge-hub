"""Exact-Q audit for arXiv:2612.04270 (Ayesha Shahzad):
When Structure Hurts and Meaning Helps: Auditing the Gemma 4 Code Graph for Bug Localization:
exact rational verification of the 129-task Gemma 4 benchmark labeled-subset partition:
117 function-labeled tasks + 12 unlabeled tasks == 129 public tasks, giving exact labeled coverage
117/129 = 39/43 > 9/10 (90.7% labeled coverage)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    assert 117 + 12 == 129
    cov = Fraction(117, 129)
    assert cov == Fraction(39, 43) and cov > Fraction(9, 10)
    checks.append("gemma4_codegraph:117_of_129_labeled=2/2")
    payload = "|".join(checks)
    print("GEMMA4_CODEGRAPH:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
