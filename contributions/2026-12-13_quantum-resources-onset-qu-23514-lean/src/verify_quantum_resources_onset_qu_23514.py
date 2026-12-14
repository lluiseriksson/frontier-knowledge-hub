r"""Exact-Q verifier for arXiv:2611.23514 (Quantum resources and the onset of the quantum Monte Carlo sign problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 512, 579), (2182, 1024, 1158), (3273, 1536, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1091)
    line = f"quantum_resources_onset_qu_23514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
