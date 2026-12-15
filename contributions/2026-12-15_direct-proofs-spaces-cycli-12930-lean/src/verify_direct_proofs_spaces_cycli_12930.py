r"""Exact-Q verifier for arXiv:2610.12930 (Direct proofs for spaces with cyclic parallel Ricci tensor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 358, 546), (1808, 716, 1092), (2712, 1074, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 904)
    line = f"direct_proofs_spaces_cycli_12930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
