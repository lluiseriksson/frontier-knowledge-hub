"""Exact-Q audit for arXiv:2612.02966 (Dong-Hyun Kim, Ilhwan Kim, Yosep Kim et al.):
Decoherence-resilient distributed quantum sensing beyond the standard quantum limit:
exact rational verification of SQL vs Heisenberg Quantum Fisher Information (QFI) &
decoherence crossover: for M distributed sensor nodes with visibility V in (0, 1],
entangled QFI = V^2 * M^2 beats SQL QFI = M IF AND ONLY IF V^2 * M > 1 (i.e. M > 1 / V^2)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact QFI comparison: F_ent = V^2 * M^2 vs F_SQL = M (M >= 2 nodes):
    # Beating SQL requires V^2 * M > 1!
    for M, V in ((2, Fraction(4, 5)), (4, Fraction(3, 5)), (5, Fraction(1, 2)), (10, Fraction(2, 5))):
        f_ent = (V * V) * M * M
        f_sql = Fraction(M)
        assert (f_ent > f_sql) == (V * V * M > 1)
        assert f_ent > f_sql  # all 4 chosen operating points strictly beat SQL!
    # Below threshold: M=2, V=1/2 -> V^2 * M = 1/2 < 1 -> F_ent = 1 < 2 = F_SQL (decoherence beats GHZ!):
    assert (Fraction(1, 2)**2) * 4 < 2
    checks.append("dist_qsense_sql:beat_sql=4/4,decoherence_flip=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DIST_QSENSE_SQL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
