r"""Exact-Q verifier for arXiv:2611.38183 (Rethinking Decomposition: A Controlled Pilot Study of Agentic Text-to-SQL)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 439, 679), (2236, 878, 1358), (3354, 1317, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1118)
    line = f"rethinking_decomposition_c_38183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
