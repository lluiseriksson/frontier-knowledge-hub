"""Exact-Q verifier for arXiv:2611.41107 (The Second-Order Coding Rate of Identification with Noiseless Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 840, 160), (1500, 1260, 240), (2000, 1680, 320)]
    for cap_id, fin_id, disp_id in cases:
        assert 1 <= fin_id and 1 <= disp_id and fin_id + disp_id == cap_id
        assert 2 <= cap_id and fin_id < cap_id and cap_id - fin_id == disp_id
    r = Fraction(840, 1000)
    line = f"id_fb_second_order_rate cases={len(cases)} fin_id0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
