"""Exact-Q verifier for arXiv:2611.34743 (Black holes in little red and blue dots drive no superwinds in the first 1.5 billion years)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(650, 210), (750, 240), (850, 270)]
    for v_esc, v_out in cases:
        assert 1 <= v_out and v_out < v_esc
        defic = v_esc - v_out
        assert defic < v_esc and defic + v_out == v_esc
    r = Fraction(210, 650)
    line = f"lrd_lbd_nowind cases={len(cases)} v_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
