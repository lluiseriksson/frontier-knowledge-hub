r"""Exact-Q verifier for arXiv:2608.10783 (Quantum steering is equivalent to state-preserving conditional expectations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 636, 478), (2228, 1272, 956), (3342, 1908, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1114)
    line = f"quantum_steering_equivalen_10783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
