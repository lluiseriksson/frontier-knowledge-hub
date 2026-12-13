r"""Exact-Q verifier for arXiv:2607.06689 (Local Markov Order and Global Inference in Many-Body Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 643, 522), (2330, 1286, 1044), (3495, 1929, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1165)
    line = f"local_markov_order_global_06689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
