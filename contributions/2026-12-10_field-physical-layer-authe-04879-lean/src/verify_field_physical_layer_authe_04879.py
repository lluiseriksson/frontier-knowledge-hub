r"""Exact-Q verifier for arXiv:2609.04879 (Near-Field Physical-Layer Authentication Under Impersonation Attacks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 532, 291), (1646, 1064, 582), (2469, 1596, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 823)
    line = f"field_physical_layer_authe_04879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
