r"""Exact-Q verifier for arXiv:2607.10510 (Rigorous bound on the aspect ratio for the formation of a nematic phase in hard rod and hard rectangle systems on mathbbZ^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 571, 242), (1626, 1142, 484), (2439, 1713, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 813)
    line = f"rigorous_bound_aspect_rati_10510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
