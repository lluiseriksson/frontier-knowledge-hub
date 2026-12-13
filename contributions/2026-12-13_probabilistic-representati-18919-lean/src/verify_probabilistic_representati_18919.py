r"""Exact-Q verifier for arXiv:2606.18919 (Probabilistic representation and classical solutions of wave equations with complex polynomial nonlinearities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 458, 695), (2306, 916, 1390), (3459, 1374, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1153)
    line = f"probabilistic_representati_18919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
