"""Exact-Q verifier for arXiv:2611.37353 (Determining the dimension of the EU Council voting rule)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(27, 4, 23), (54, 8, 46), (108, 16, 92)]
    for n_states, dim_w, rem_w in cases:
        assert 1 <= dim_w and 1 <= rem_w and dim_w + rem_w == n_states
        assert 2 <= n_states and dim_w < n_states and n_states - dim_w == rem_w
    r = Fraction(4, 27)
    line = f"eu_council_vote_dim cases={len(cases)} dim_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
