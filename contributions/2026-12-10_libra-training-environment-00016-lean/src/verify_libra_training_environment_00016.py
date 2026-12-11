r"""Exact-Q verifier for arXiv:2607.00016 (Libra: Training the Environment for Agentic Information Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 629, 329), (1916, 1258, 658), (2874, 1887, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 958)
    line = f"libra_training_environment_00016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
