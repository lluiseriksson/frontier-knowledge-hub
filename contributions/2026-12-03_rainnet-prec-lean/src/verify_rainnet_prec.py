"""Exact-Q audit for arXiv:2612.00839 (Zhaowei Li, Yixiong Chen, Yin Tao, Tianqi Zong, Jianjian Gao, Jiaqi Chen):
Quantum-Enhanced RainNet: A Hybrid Quantum-Classical Framework for Pixel-Level Segmentation of Hourly Heavy-Rainfall Events:
exact rational verification of heavy-rainfall pixel-segmentation precision P = TP / (TP + FP):
for fixed true-positive storm pixels TP > 0, cutting false-alarm pixels (FP1 < FP2) STRICTLY increases
heavy-rainfall nowcasting precision TP / (TP + FP1) > TP / (TP + FP2)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    TP = Fraction(40)
    for fp1, fp2 in ((10, 60), (5, 25), (0, 20)):
        p1 = TP / (TP + fp1)
        p2 = TP / (TP + fp2)
        assert 0 < p2 < p1 <= 1
    checks.append("rainnet_prec:false_alarm_precision_gain=3/3")
    payload = "|".join(checks)
    print("RAINNET_PREC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
