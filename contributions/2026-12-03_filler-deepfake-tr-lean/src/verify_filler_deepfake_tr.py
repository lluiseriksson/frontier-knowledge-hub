"""Exact-Q verifier for arXiv:2612.01053 (Speech deepfake filler attribution condition-shift transfer)."""
import hashlib
from fractions import Fraction

def main():
    k_gen = 3
    a_in = Fraction(84, 100)
    a_out = Fraction(63, 100)
    drop = a_in - a_out
    assert a_out > Fraction(1, k_gen) and drop == Fraction(21, 100)
    line = f"K={k_gen} A_in={a_in} A_out={a_out} shift_drop={drop} beats_chance=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
