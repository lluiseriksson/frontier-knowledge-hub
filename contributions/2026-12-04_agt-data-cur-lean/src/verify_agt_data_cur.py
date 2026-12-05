"""Exact-Q verifier for arXiv:2612.06252 (Agentic data curation filtering purity precision lift)."""
import hashlib
from fractions import Fraction

def main():
    # Dropping k_bad >= 1 noisy trajectories from (n_good + n_bad) raises dataset purity strictly!
    cases = [(60, 40, 30), (100, 50, 40), (80, 20, 15)]
    for n_good, n_bad, k_drop in cases:
        p0 = Fraction(n_good, n_good + n_bad)
        p1 = Fraction(n_good, n_good + (n_bad - k_drop))
        assert p0 < p1
    r = Fraction(60, 60 + 40 - 30)
    line = f"agt_data_cur cases={len(cases)} purity_after0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
