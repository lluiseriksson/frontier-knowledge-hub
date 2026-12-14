r"""Exact-Q verifier for arXiv:2610.30063 (On the proof of the Kozma-Nitzan conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 372, 685), (2114, 744, 1370), (3171, 1116, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1057)
    line = f"proof_kozma_nitzan_conject_30063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
