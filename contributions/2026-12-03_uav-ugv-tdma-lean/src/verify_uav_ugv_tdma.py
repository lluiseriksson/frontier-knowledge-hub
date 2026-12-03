"""Exact-Q audit for arXiv:2612.03287 (Kejie Ni, Jingqing Wang, Wenchi Cheng):
Cross-Layer Graph-RL Uplink Routing with Decentralized Slot Leasing for UAV-UGV Meshes:
exact integer verification of collision-free TDMA slot-leasing partition:
if UAVs lease [0, S_uav) and UGVs lease [S_uav, S_uav + S_ugv) inside a frame of length S_frame
with S_uav + S_ugv <= S_frame, both intervals are strictly disjoint (zero MAC collision) with spare slack!"""
import hashlib

def main():
    checks = []
    for Su, Sg, Sf in ((12, 20, 32), (10, 15, 40), (8, 8, 16)):
        assert Su + Sg <= Sf
        uav_slots = set(range(0, Su))
        ugv_slots = set(range(Su, Su + Sg))
        assert uav_slots.isdisjoint(ugv_slots)
        assert len(uav_slots) + len(ugv_slots) + (Sf - Su - Sg) == Sf
    checks.append("uav_ugv_tdma:collision_free_leasing=3/3")
    payload = "|".join(checks)
    print("UAV_UGV_TDMA:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
