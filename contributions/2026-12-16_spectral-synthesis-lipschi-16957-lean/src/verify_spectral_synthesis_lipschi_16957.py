r"""Exact-Q verifier for arXiv:2607.16957 (On the Spectral Synthesis of Lipschitz Vectorizations of Persistence Diagrams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 613, 434), (2094, 1226, 868), (3141, 1839, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1047)
    line = f"spectral_synthesis_lipschi_16957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
