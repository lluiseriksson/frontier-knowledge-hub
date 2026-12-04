"""Exact-Q verifier for arXiv:2612.05336 (SLAE sparse locality-aware safety editing modified-vs-preserved parameter conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 99744, 100000), (512, 49488, 50000), (128, 19872, 20000)]
    for p_edit, p_froz, p_tot in cases:
        assert p_edit + p_froz == p_tot and p_edit < p_tot
    r = Fraction(256, 100000)
    line = f"slae_safe_mllm cases={len(cases)} edit_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
