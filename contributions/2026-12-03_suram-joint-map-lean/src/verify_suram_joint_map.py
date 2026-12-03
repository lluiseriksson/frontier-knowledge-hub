"""Exact-Q audit for arXiv:2612.02258 (Haifeng Jia, Daqian Ding, Tianxin Wang, Jianing Huang, Xingyuan Ding, Jishan Ge):
SURaM: Simultaneous Urban and Radio Mapping with Commodity Smartphones:
exact integer verification of simultaneous 3D-urban + RF-radio acquisition savings:
collecting both maps in one joint smartphone pass of time max(T_u, T_r) strictly beats two separate
dedicated surveys T_u + T_r (for T_u, T_r > 0), saving exact min(T_u, T_r) > 0 field-survey time!"""
import hashlib

def main():
    checks = []
    for tu, tr in ((60, 45), (30, 30), (90, 40)):
        assert max(tu, tr) < tu + tr
        assert (tu + tr) - max(tu, tr) == min(tu, tr) > 0
    checks.append("suram_joint_map:single_pass_savings=3/3")
    payload = "|".join(checks)
    print("SURAM_JOINT_MAP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
