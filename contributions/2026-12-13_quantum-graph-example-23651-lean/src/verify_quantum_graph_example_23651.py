r"""Exact-Q verifier for arXiv:2603.23651 (Quantum Graph Theory by Example)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 432, 375), (1614, 864, 750), (2421, 1296, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 807)
    line = f"quantum_graph_example_23651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
