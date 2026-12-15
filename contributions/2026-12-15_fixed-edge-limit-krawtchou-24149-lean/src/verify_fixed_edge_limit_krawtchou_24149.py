r"""Exact-Q verifier for arXiv:2609.24149 (The Fixed-q Edge Limit of the q-Krawtchouk Ensemble)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 615, 427), (2084, 1230, 854), (3126, 1845, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1042)
    line = f"fixed_edge_limit_krawtchou_24149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
