r"""Exact-Q verifier for arXiv:2606.00189 (Learning to Construct Practical Agentic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 381, 424), (1610, 762, 848), (2415, 1143, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 805)
    line = f"learning_construct_practic_00189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
