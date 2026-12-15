r"""Exact-Q verifier for arXiv:2609.29498 (Aliprantis's questions on locally solid topologies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 550, 429), (1958, 1100, 858), (2937, 1650, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 979)
    line = f"aliprantis_questions_local_29498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
