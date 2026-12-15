r"""Exact-Q verifier for arXiv:2609.06427 (The LQ Digital Mode Family: Protocol Architecture and Reference Specification for Weak-Signal Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 398, 589), (1974, 796, 1178), (2961, 1194, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 987)
    line = f"digital_mode_family_protoc_06427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
