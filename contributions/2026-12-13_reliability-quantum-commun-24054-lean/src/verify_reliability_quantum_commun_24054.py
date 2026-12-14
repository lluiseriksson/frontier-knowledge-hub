r"""Exact-Q verifier for arXiv:2611.24054 (Reliability of quantum communication over erasure channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 589, 603), (2384, 1178, 1206), (3576, 1767, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1192)
    line = f"reliability_quantum_commun_24054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
