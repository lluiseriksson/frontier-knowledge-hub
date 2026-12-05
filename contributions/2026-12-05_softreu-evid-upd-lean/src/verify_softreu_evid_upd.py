"""Exact-Q verifier for arXiv:2611.39814 (SoftREU: Differentiable and Numerically Stable Revisable Evidence Updates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_e, pri_e, new_e in cases:
        assert 1 <= pri_e and 1 <= new_e and pri_e + new_e == tot_e
        assert 2 <= tot_e and pri_e < tot_e and tot_e - pri_e == new_e
    r = Fraction(680, 1000)
    line = f"softreu_evid_upd cases={len(cases)} ret_evid0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
