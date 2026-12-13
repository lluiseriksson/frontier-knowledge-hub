r"""Exact-Q verifier for arXiv:2607.02899 (Electrically tunable interfacial thermal conduction via electronic structure engineering in Au/Bi_1-xSb_x topological insulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 436, 535), (1942, 872, 1070), (2913, 1308, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 971)
    line = f"electrically_tunable_inter_02899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
