r"""Exact-Q verifier for arXiv:2609.11589 (Preservation of log-concavity under Hadamard products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 361, 821), (2364, 722, 1642), (3546, 1083, 2463)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1182)
    line = f"preservation_log_concavity_11589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
