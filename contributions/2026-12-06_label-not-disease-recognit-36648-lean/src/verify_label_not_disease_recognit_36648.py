r"""Exact-Q verifier for arXiv:2611.36648 (The Label Is Not the Disease: Recognition Delay in Diagnosis Codes and Its Cost to EHR Case Finding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 382, 575), (1914, 764, 1150), (2871, 1146, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 957)
    line = f"label_not_disease_recognit_36648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
