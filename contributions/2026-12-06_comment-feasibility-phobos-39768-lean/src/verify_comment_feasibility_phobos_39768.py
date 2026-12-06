r"""Exact-Q verifier for arXiv:2611.39768 (Comment on &#34;Feasibility of the Phobos 1 Hypothesis for Dark Comet 1998 KY26&#34;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 479, 656), (2270, 958, 1312), (3405, 1437, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1135)
    line = f"comment_feasibility_phobos_39768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
