"""Exact-Q verifier for arXiv:2612.05834 (HAFAR hallucination-aware filtering recommender precision lift)."""
import hashlib
from fractions import Fraction

def main():
    # Filtering k_drop >= 1 hallucinated recommendations strictly raises precision n_rel / (n_rel + n_hall - k_drop)
    # Cross-multiplied exact form: n_rel * (n_rel + n_hall - k_drop) < n_rel * (n_rel + n_hall)
    cases = [(12, 8, 5), (20, 10, 7), (15, 5, 4)]
    for n_rel, n_hall, k_drop in cases:
        p0 = Fraction(n_rel, n_rel + n_hall)
        p1 = Fraction(n_rel, n_rel + (n_hall - k_drop))
        assert p0 < p1
    r = Fraction(12, 12 + 8 - 5)
    line = f"hafar_rec_sys cases={len(cases)} prec_after0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
