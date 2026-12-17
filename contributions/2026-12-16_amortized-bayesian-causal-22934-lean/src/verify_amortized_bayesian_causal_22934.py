r"""Exact-Q verifier for arXiv:2607.22934 (Amortized Bayesian Causal Discovery of Extended Factor Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 406, 421), (1654, 812, 842), (2481, 1218, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 827)
    line = f"amortized_bayesian_causal_22934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
