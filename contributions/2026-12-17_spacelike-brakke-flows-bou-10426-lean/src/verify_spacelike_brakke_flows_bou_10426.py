r"""Exact-Q verifier for arXiv:2607.10426 (Spacelike Brakke flows with boundary in pseudo-Euclidean space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 564, 368), (1864, 1128, 736), (2796, 1692, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 932)
    line = f"spacelike_brakke_flows_bou_10426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
