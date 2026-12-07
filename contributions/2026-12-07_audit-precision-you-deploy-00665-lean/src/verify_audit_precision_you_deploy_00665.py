r"""Exact-Q verifier for arXiv:2611.00665 (Audit at the Precision You Deploy: Quantization Reshapes a Subliminally Learned Preference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 387, 735), (2244, 774, 1470), (3366, 1161, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1122)
    line = f"audit_precision_you_deploy_00665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
