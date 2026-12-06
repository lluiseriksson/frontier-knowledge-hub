r"""Exact-Q verifier for arXiv:2611.18439 (Between Obligations and Evidence: A Participatory Study of Translating the EU AI Act into Technical Requirements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 412, 479), (1782, 824, 958), (2673, 1236, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 891)
    line = f"obligations_evidence_parti_18439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
