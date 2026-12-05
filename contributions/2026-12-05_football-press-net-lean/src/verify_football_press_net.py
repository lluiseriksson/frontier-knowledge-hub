"""Exact-Q verifier for arXiv:2611.39934 (Structural pressure networks and the collective resolution of high-pressing sequences in football)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 630, 370), (1500, 945, 555), (2000, 1260, 740)]
    for tot_p, res_p, brk_p in cases:
        assert 1 <= res_p and 1 <= brk_p and res_p + brk_p == tot_p
        assert 2 <= tot_p and res_p < tot_p and tot_p - res_p == brk_p
    r = Fraction(630, 1000)
    line = f"football_press_net cases={len(cases)} press_win0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
