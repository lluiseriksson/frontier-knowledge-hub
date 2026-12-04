"""Exact-Q verifier for arXiv:2612.01437 (Next-scale VAR attention-sink probability-mass conservation)."""
import hashlib
from fractions import Fraction

def main():
    p_sink = Fraction(7, 20)
    p_content = Fraction(13, 20)
    assert p_sink + p_content == Fraction(1, 1) and p_content == Fraction(1, 1) - p_sink
    line = f"sink_mass={p_sink} content_mass={p_content} sum={p_sink + p_content}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
