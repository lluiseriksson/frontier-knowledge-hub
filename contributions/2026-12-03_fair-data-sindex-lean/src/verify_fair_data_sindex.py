#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.00788 (FAIR data spread S-index)."""
import hashlib
from fractions import Fraction

def main() -> None:
    reusing_papers = [
        {"A", "B", "C", "D"},
        {"C", "D", "E", "F", "G"},
        {"A", "G", "H"},
    ]
    seen = set()
    hist = []
    for p in reusing_papers:
        prev = len(seen)
        ov = len(seen & p)
        seen = seen | p
        assert len(seen) == prev + len(p) - ov
        assert len(seen) >= prev
        hist.append(len(seen))
    assert hist == [4, 7, 8]
    raw_sum = sum(len(p) for p in reusing_papers)
    dedup_ratio = Fraction(len(seen), raw_sum)
    lines = [f"s_index_hist={hist} raw_sum={raw_sum} dedup_ratio={dedup_ratio}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
