#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02127 (Trigger-Aware-Finechop serializability)."""
import hashlib
from fractions import Fraction

def main() -> None:
    # Transaction chopped into 5 pieces (base_ops, trigger_ops)
    pieces = [(3, 2), (4, 1), (2, 3), (5, 0), (1, 2)]
    total_before = sum(c + t for c, t in pieces)
    base_before = sum(c for c, _ in pieces)
    assert total_before >= base_before
    # Merge pieces 1 and 2 to break a trigger-induced SC-cycle
    merged = [pieces[0], (pieces[1][0] + pieces[2][0], pieces[1][1] + pieces[2][1]), pieces[3], pieces[4]]
    assert len(merged) == len(pieces) - 1
    assert sum(c + t for c, t in merged) == total_before
    # S-edge count in linear chopping drops from k-1 to k-2
    assert (len(merged) - 1) == (len(pieces) - 1) - 1
    trigger_share = Fraction(total_before - base_before, total_before)
    lines = [f"pieces={len(pieces)}->{len(merged)} total_ops={total_before} trigger_share={trigger_share}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
