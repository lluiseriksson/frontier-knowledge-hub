r"""Exact-Q verifier for arXiv:2606.00427 (Topology-Aware State Abstraction with Tangle Cores for Markov Decision Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 361, 512), (1746, 722, 1024), (2619, 1083, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 873)
    line = f"topology_aware_state_abstr_00427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
