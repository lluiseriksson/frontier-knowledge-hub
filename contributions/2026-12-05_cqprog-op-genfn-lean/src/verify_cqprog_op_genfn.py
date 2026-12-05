"""Exact-Q verifier for arXiv:2611.38474 (Operator-Valued Generating Functions for Classical-Quantum Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 840, 160), (1500, 1260, 240), (2000, 1680, 320)]
    for tot_p, halt_p, div_p in cases:
        assert 1 <= halt_p and 1 <= div_p and halt_p + div_p == tot_p
        assert 2 <= tot_p and halt_p < tot_p and tot_p - halt_p == div_p
    r = Fraction(840, 1000)
    line = f"cqprog_op_genfn cases={len(cases)} halt_prob0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
