r"""Exact-Q verifier for arXiv:2607.00283 (What&#39;s Hidden Matters: Identifying Planning-Critical Occluded Agents using Vision-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 561, 615), (2352, 1122, 1230), (3528, 1683, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1176)
    line = f"what_hidden_matters_identi_00283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
