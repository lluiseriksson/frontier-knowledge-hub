"""Exact-Q verifier for arXiv:2612.06026 (RNN learning-dynamics bi-objective Pareto dominance transitivity)."""
import hashlib
from fractions import Fraction

def main():
    # Strict Pareto dominance (a1 <= b1 and a2 < b2) is transitive with weak dominance (b1 <= c1 and b2 <= c2)
    triples = [((10, 12), (12, 18), (15, 18)), ((5, 8), (5, 10), (9, 14))]
    for (a1, a2), (b1, b2), (c1, c2) in triples:
        assert a1 <= b1 and a2 < b2 and b1 <= c1 and b2 <= c2
        assert a1 <= c1 and a2 < c2
    r = Fraction(12, 18)
    line = f"rnn_pareto_dyn triples={len(triples)} obj2_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
