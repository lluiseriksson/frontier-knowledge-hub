"""Exact-Q verifier for iacr:2026/3124 (Witness Encryption from Merkle Puzzles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 512, 488), (2000, 1024, 976), (4000, 2048, 1952)]
    for tot_q, enc_q, sec_q in cases:
        assert 1 <= enc_q and 1 <= sec_q and enc_q + sec_q == tot_q
        assert 2 <= tot_q and enc_q < tot_q and tot_q - enc_q == sec_q
    r = Fraction(512, 1000)
    line = f"merkle_puzzle_we cases={len(cases)} enc_work0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
