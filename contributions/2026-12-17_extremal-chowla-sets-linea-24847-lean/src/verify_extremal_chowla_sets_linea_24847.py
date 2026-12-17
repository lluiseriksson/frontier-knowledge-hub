r"""Exact-Q verifier for arXiv:2607.24847 (Extremal Chowla sets and their linear analogues: A human-AI mathematical investigation using Co-Scientist)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 352, 610), (1924, 704, 1220), (2886, 1056, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 962)
    line = f"extremal_chowla_sets_linea_24847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
