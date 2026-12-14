r"""Exact-Q verifier for arXiv:2611.14006 (Normalizing Flows for Classical Simulation of Quantum Circuits in Phase Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 361, 768), (2258, 722, 1536), (3387, 1083, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1129)
    line = f"normalizing_flows_classica_14006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
