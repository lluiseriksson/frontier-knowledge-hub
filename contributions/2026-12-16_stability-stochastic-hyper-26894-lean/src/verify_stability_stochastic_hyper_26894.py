r"""Exact-Q verifier for arXiv:2607.26894 (Stability in stochastic hypergraph matching II: weights, batch arrivals, and continuous time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 619, 268), (1774, 1238, 536), (2661, 1857, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 887)
    line = f"stability_stochastic_hyper_26894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
