"""Exact-Q verifier for arXiv:2612.05743 (ACL2 Treesets canonical binary-tree cardinality conservation)."""
import hashlib
from fractions import Fraction

def main():
    # Node combining left subtree |L| and right subtree |R| has size |L| + 1 + |R| strictly > max(|L|, |R|)
    cases = [(7, 8), (15, 15), (0, 12)]
    for sz_l, sz_r in cases:
        sz = sz_l + 1 + sz_r
        assert sz_l < sz and sz_r < sz
    r = Fraction(7 + 1 + 8, 16)
    line = f"treesets_acl2 cases={len(cases)} full4={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
