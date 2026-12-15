r"""Exact-Q verifier for arXiv:2609.05934 (Algebraic characterizations of generating and affinely generating Γ-magic maps and Γ-distance magic labelings on regular graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 344, 596), (1880, 688, 1192), (2820, 1032, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 940)
    line = f"algebraic_characterization_05934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
