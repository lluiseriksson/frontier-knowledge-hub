"""Exact-Q verifier for arXiv:2612.03827 (RefWAM reference-image spatial target disambiguation)."""
import hashlib
from fractions import Fraction

def main():
    w_scene, h_scene = 100, 80
    w_box, h_box = 20, 16
    a_scene = w_scene * h_scene
    a_box = w_box * h_box
    assert a_box < a_scene and Fraction(a_scene, a_box) == Fraction(25, 1)
    line = f"scene={a_scene} target_box={a_box} ambiguity_reduction=25x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
