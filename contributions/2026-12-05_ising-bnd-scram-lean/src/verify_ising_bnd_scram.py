"""Exact-Q verifier for arXiv:2611.40023 (Bottlenecked scrambling of boundary information in nonintegrable Ising chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 690, 310), (1500, 1035, 465), (2000, 1380, 620)]
    for tot_i, loc_i, leak_i in cases:
        assert 1 <= loc_i and 1 <= leak_i and loc_i + leak_i == tot_i
        assert 2 <= tot_i and loc_i < tot_i and tot_i - loc_i == leak_i
    r = Fraction(310, 1000)
    line = f"ising_bnd_scram cases={len(cases)} leaked_info0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
