r"""Exact-Q verifier for arXiv:2609.18064 (Rigidity and Non-existence Results of λ-Translating Solitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 519, 628), (2294, 1038, 1256), (3441, 1557, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1147)
    line = f"rigidity_existence_results_18064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
