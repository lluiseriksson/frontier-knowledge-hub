"""Exact-Q verifier for arXiv:2612.00284 (Approximate reverse indexing for ephemeral live streams)."""
import hashlib
from fractions import Fraction

def main():
    l_streams, u_users, k_probe = 5000, 1000000, 250
    rev_ops = l_streams * k_probe
    fwd_ops = l_streams * u_users
    assert rev_ops < fwd_ops
    assert Fraction(fwd_ops, rev_ops) == Fraction(u_users, k_probe) == Fraction(4000, 1)
    line = f"rev_ops={rev_ops} fwd_ops={fwd_ops} speedup={Fraction(fwd_ops, rev_ops)}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
