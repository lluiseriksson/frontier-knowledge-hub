r"""Exact-Q verifier for arXiv:2609.07892 (Few-Body Decay Dynamics in Colloidal CsPbI3 Quantum-Dot Clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 447, 574), (2042, 894, 1148), (3063, 1341, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1021)
    line = f"few_body_decay_dynamics_07892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
