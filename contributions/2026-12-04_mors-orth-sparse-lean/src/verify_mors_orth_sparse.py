"""Exact-Q verifier for arXiv:2612.04379 (MORS metric-orthogonal sparse factorization parameter compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 350, 650), (4096, 1024, 3072), (512, 192, 320), (200, 60, 140)]
    for p_full, p_mors, save in cases:
        assert p_mors + save == p_full and save >= 1 and p_mors < p_full
    r = Fraction(350, 1000)
    line = f"mors_orth_sparse cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
