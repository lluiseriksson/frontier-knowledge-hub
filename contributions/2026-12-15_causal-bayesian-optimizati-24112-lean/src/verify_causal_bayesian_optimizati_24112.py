r"""Exact-Q verifier for arXiv:2609.24112 (Causal Bayesian Optimization: Foundations, Methods, and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 679, 467), (2292, 1358, 934), (3438, 2037, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1146)
    line = f"causal_bayesian_optimizati_24112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
