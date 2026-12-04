"""Exact-Q audit for arXiv:2612.03741 (M Mohaiminul Islam, Taukir Ahmed):
ALPS: Admissible Locality and Payload Semantics for Region-Based Parallel Mining:
exact integer verification of region-split debit overdraft hazard:
two parallel regions reading starting balance B = 100 each locally validate a debit d1 = 60 <= 100
and d2 = 70 <= 100, YET merging both accepted debits yields B - (d1 + d2) = -30 < 0 (double-spend overdraft)!"""
import hashlib

def main():
    checks = []
    for B, d1, d2 in ((100, 60, 70), (50, 40, 30), (10, 6, 6)):
        assert d1 <= B and d2 <= B
        assert B - (d1 + d2) < 0
    checks.append("alps_split_deb:parallel_overdraft_3=3/3")
    payload = "|".join(checks)
    print("ALPS_SPLIT_DEB:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
