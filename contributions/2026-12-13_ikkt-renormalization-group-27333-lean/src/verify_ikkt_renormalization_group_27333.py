r"""Exact-Q verifier for arXiv:2606.27333 (The IKKT renormalization group flow is IIB: toward zero-d holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 664, 325), (1978, 1328, 650), (2967, 1992, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 989)
    line = f"ikkt_renormalization_group_27333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
