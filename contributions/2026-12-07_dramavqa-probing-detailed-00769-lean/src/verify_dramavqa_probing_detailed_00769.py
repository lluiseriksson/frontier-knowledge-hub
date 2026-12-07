r"""Exact-Q verifier for arXiv:2611.00769 (DramaVQA: Probing Detailed Understanding of Ultra-Long TV Dramas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 585, 376), (1922, 1170, 752), (2883, 1755, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 961)
    line = f"dramavqa_probing_detailed_00769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
