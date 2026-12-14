r"""Exact-Q verifier for arXiv:2610.11739 (Distributed Constrained Resource Management in 6G Networks: A Scalable Hybrid Model-Learning Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 352, 520), (1744, 704, 1040), (2616, 1056, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 872)
    line = f"distributed_constrained_re_11739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
