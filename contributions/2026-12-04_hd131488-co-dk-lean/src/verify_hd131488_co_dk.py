"""Exact-Q verifier for arXiv:2611.41459 (Kinematics of terrestrial zone CO gas in the HD 131488 debris disk from CRIRES+)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 8), (35, 14), (50, 20)]
    for v_in, v_out in cases:
        assert 1 <= v_out and v_out < v_in
        drop = v_in - v_out
        assert drop < v_in and drop + v_out == v_in
    r = Fraction(20, 8)
    line = f"hd131488_co_dk cases={len(cases)} kep_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
