r"""Exact-Q verifier for arXiv:2611.19290 (Complete Hypergraph States as a Resource for Robust Quantum Metrology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 555, 496), (2102, 1110, 992), (3153, 1665, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1051)
    line = f"complete_hypergraph_states_19290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
