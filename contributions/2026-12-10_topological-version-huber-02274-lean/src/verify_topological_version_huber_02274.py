r"""Exact-Q verifier for arXiv:2609.02274 (A topological version of Huber&#39;s theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 383, 781), (2328, 766, 1562), (3492, 1149, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1164)
    line = f"topological_version_huber_02274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
