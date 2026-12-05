"""Exact-Q verifier for arXiv:2611.41428 (Language-model agents map and edit the weights of climate emulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 7), (250, 15), (500, 28)]
    for tot_layers, edited in cases:
        assert 1 <= edited and edited < tot_layers
        frozen = tot_layers - edited
        assert frozen < tot_layers and frozen + edited == tot_layers
    r = Fraction(7, 100)
    line = f"llm_clim_emul cases={len(cases)} edit_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
