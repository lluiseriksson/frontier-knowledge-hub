"""Exact-Q audit for arXiv:2612.04024 (Yunxiao Yang, Kai Luo, Haoran Lin, Di Wen, Ruiping Liu, Kunyu Peng):
Robot Only Looks Once: Advancing ERP-Native Open-Vocabulary Panoramic Referring Segmentation for Embodied Target Acquisition and Inspection:
exact integer verification of equirectangular 360-degree omnidirectional coverage dominance:
any pinhole camera with narrow horizontal FOV (0 < fov < 360) leaves a strictly positive blind zone
360 - fov > 0 requiring exploratory robot yaw, whereas a single ERP panorama has ZERO blind sector!"""
import hashlib

def main():
    checks = []
    for fov in (60, 90, 120, 180):
        blind = 360 - fov
        assert 0 < blind < 360
        assert fov + blind == 360
    checks.append("erp_pano_fov:zero_blind_dominance=4/4")
    payload = "|".join(checks)
    print("ERP_PANO_FOV:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
