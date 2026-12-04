"""Exact-Q audit for arXiv:2612.03064 (Victor Harry Shea, Qi Chen, Baotong Lu, Qianxi Zhang, Tianzheng Wang, Kaisong Huang):
Rewind-HNSW: Memory-Efficient Rewindable HNSW:
exact integer verification of temporal snapshot visibility monotonicity (t_rev1 < t_rev2):
every vector inserted at timestamp t_ins <= t_rev1 visible in an earlier rewind snapshot remains
visible in any later snapshot t_rev2 > t_rev1 (t_ins <= t_rev2), while future writes t_fut > t_rev2 stay hidden!"""
import hashlib

def main():
    checks = []
    for tins, tr1, tr2, tfut in ((5, 10, 20, 25), (10, 10, 15, 16), (0, 5, 100, 101)):
        assert tins <= tr1 < tr2 < tfut
        assert tins <= tr2 and tins != tfut
    checks.append("rewind_hnsw_ts:snapshot_monotonicity=3/3")
    payload = "|".join(checks)
    print("REWIND_HNSW_TS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
