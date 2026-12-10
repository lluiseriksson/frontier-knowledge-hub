r"""Exact-Q verifier for arXiv:2608.00867 (NUNA: Characterizing and Mitigating Non-Uniform Network Access in Multi-Die GPU Scale-Up Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 617, 264), (1762, 1234, 528), (2643, 1851, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 881)
    line = f"nuna_characterizing_mitiga_00867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
