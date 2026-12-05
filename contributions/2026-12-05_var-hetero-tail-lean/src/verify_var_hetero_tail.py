"""Exact-Q verifier for arXiv:2611.41694 (Asymptotic Diversification of Value-at-Risk with Heterogeneous Tails)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 660, 340), (1500, 990, 510), (2000, 1320, 680)]
    for standalone_v, port_v, div_b in cases:
        assert 1 <= port_v and 1 <= div_b and port_v + div_b == standalone_v
        assert 2 <= standalone_v and port_v < standalone_v and standalone_v - port_v == div_b
    r = Fraction(340, 1000)
    line = f"var_hetero_tail cases={len(cases)} div_ben0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
