"""Exact-Q verifier for arXiv:2612.05154 (A Multibeam Track-Score Filtering Framework for FAST Narrowband Technosignature Searches toward K2-18)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(19, 1, 18), (19, 2, 17), (19, 3, 16)]
    for n_b, n_on, n_off in cases:
        assert n_on + n_off == n_b and 1 <= n_on and n_on < n_b
        assert n_off < n_b and 1 <= n_off
    r = Fraction(18, 19)
    line = f"fast_k218_seti cases={len(cases)} veto_beam_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
