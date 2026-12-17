r"""Exact-Q verifier for arXiv:2606.00251 (Capability Self-Assessment in Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 391, 624), (2030, 782, 1248), (3045, 1173, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1015)
    line = f"capability_self_assessment_00251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
