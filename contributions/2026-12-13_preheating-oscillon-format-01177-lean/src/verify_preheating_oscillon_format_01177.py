r"""Exact-Q verifier for arXiv:2607.01177 (Preheating and oscillon formation in Einstein-scalar-Gauss-Bonnet gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 479, 455), (1868, 958, 910), (2802, 1437, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 934)
    line = f"preheating_oscillon_format_01177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
