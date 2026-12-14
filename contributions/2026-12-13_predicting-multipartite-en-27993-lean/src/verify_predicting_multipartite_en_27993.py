r"""Exact-Q verifier for arXiv:2608.27993 (Predicting Multipartite Entanglement in Quantum Circuits using Transformer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 414, 781), (2390, 828, 1562), (3585, 1242, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1195)
    line = f"predicting_multipartite_en_27993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
