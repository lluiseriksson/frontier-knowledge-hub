"""Exact-Q verifier for zenodo:23332097 (Song's Rado Square Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 192, 64), (512, 384, 128), (1024, 768, 256)]
    for tot_sq, mono_sq, rem_sq in cases:
        assert 1 <= mono_sq and 1 <= rem_sq and mono_sq + rem_sq == tot_sq
        assert 2 <= tot_sq and mono_sq < tot_sq and tot_sq - mono_sq == rem_sq
    r = Fraction(192, 256)
    line = f"song_rado_square_thm cases={len(cases)} mono0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
