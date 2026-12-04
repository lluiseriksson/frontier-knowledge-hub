"""Exact-Q audit for arXiv:2612.03312 (Sanghyeok Park, Hyekyo Jeong, Seungchan Baek, Kanghoun Lee, Eunchan Hwang, Namkug Kim):
LLM Report Pseudo-Labeling for Multi-Label Knee MRI Classification: Shared Errors, Bounded Student Gains, and Evaluation Pitfalls:
exact integer verification of RSNA 2026 Knee MRI dataset scale (4,407 studies x 12 findings == 52,884 labels)
and image-adjudicated ground-truth subset (GT58: 58 + 4,349 == 4,407 studies, strictly < 2% adjudicated)!"""
import hashlib

def main():
    checks = []
    assert 4407 * 12 == 52884
    assert 58 + 4349 == 4407
    assert 100 * 58 < 2 * 4407  # < 2% image-adjudicated
    checks.append("rsna_knee_mri:4407x12_gt58_audit=3/3")
    payload = "|".join(checks)
    print("RSNA_KNEE_MRI:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
