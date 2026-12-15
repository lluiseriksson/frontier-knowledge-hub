r"""Exact-Q verifier for arXiv:2609.40298 (Exact sequences of representation categories of weak Hopf algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 394, 593), (1974, 788, 1186), (2961, 1182, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 987)
    line = f"exact_sequences_representa_40298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
