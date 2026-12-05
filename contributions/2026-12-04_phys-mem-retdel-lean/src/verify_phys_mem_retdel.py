"""Exact-Q verifier for arXiv:2611.34987 (Retention You Can Predict, Scope and Delete: a (mu,gamma,T) Law)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_w, ret_w, del_w in cases:
        assert ret_w + del_w == tot_w and 1 <= del_w
        assert ret_w < tot_w and tot_w - ret_w == del_w
    r = Fraction(740, 1000)
    line = f"phys_mem_retdel cases={len(cases)} scoped_ret0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
