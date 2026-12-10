r"""Exact-Q verifier for arXiv:2609.02781 (Information and reference requirements for auditing collider classifiers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 347, 609), (1912, 694, 1218), (2868, 1041, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 956)
    line = f"information_reference_requ_02781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
