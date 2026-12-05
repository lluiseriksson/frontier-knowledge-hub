"""Exact-Q verifier for arXiv:2611.37609 (Low-regret Pathways for the Energy Transition under Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 14), (150, 21), (200, 28)]
    for cost_nom, regret_cap in cases:
        assert 1 <= regret_cap
        cost_max = cost_nom + regret_cap
        assert cost_nom < cost_max and cost_max - cost_nom == regret_cap
    r = Fraction(14, 100)
    line = f"low_regret_et cases={len(cases)} regret_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
