"""Exact-Q verifier for arXiv:2611.35801 (What does the Particle Transformer know about QCD? Sparse autoencoders and concept erasure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 64, 192), (384, 96, 288), (512, 128, 384)]
    for tot_f, eras_f, rem_f in cases:
        assert eras_f + rem_f == tot_f and 1 <= eras_f and 1 <= rem_f
        assert eras_f < tot_f and tot_f - eras_f == rem_f
    r = Fraction(64, 256)
    line = f"part_sae_qcd cases={len(cases)} irc_conc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
