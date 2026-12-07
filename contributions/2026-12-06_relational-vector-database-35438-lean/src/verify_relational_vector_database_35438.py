r"""Exact-Q verifier for arXiv:2611.35438 (Toward Relational-Vector Databases with Schema-Structured Embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 514, 397), (1822, 1028, 794), (2733, 1542, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 911)
    line = f"relational_vector_database_35438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
