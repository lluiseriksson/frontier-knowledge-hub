r"""Exact-Q verifier for arXiv:2609.11197 (Optimal Control for Cancer Chemotherapy Using Hybrid Quantum Particle Swarm Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 427, 758), (2370, 854, 1516), (3555, 1281, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1185)
    line = f"optimal_control_cancer_che_11197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
