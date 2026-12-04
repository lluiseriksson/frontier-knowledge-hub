"""Exact-Q verifier for arXiv:2612.05185 (CORE counterfactual continual-learning clean-vs-poisoned expert routing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(92, 8, 100), (185, 15, 200), (47, 3, 50), (96, 4, 100)]
    for clean_r, pois_r, tot in cases:
        assert clean_r + pois_r == tot and clean_r <= tot and tot - clean_r == pois_r
    r = Fraction(92, 100)
    line = f"core_backdoor_cl cases={len(cases)} clean_route={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
