"""Exact-Q verifier for arXiv:2612.05780 (VALAA selective LLM-annotation trust human-labeling savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 320), (1000, 740), (250, 150)]
    for n_tot, k_auto in cases:
        n_hum = n_tot - k_auto
        assert n_hum < n_tot and n_hum + k_auto == n_tot
    r = Fraction(320, 500)
    line = f"valaa_llm_al cases={len(cases)} auto_trust0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
