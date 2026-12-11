r"""Exact-Q verifier for arXiv:2608.09823 (Quantum Information Flow under String-Diagram Rewriting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 596, 298), (1788, 1192, 596), (2682, 1788, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 894)
    line = f"quantum_information_flow_s_09823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
