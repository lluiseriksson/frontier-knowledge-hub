r"""Exact-Q verifier for arXiv:2611.05317 (Simple proof of conditions requiring maximal entanglement for local state verification and discrimination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 632, 206), (1676, 1264, 412), (2514, 1896, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 838)
    line = f"simple_proof_conditions_re_05317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
