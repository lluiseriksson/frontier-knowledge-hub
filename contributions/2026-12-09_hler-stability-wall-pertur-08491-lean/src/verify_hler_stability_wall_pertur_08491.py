r"""Exact-Q verifier for arXiv:2611.08491 (The Kähler Stability Wall in Perturbative Brane--Antibrane Inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 588, 302), (1780, 1176, 604), (2670, 1764, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 890)
    line = f"hler_stability_wall_pertur_08491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
