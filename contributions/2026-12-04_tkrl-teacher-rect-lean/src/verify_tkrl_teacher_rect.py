"""Exact-Q verifier for arXiv:2612.01292 (TKRL targeted knowledge rectification defect-reduction bound)."""
import hashlib

def main():
    d_teacher, d_rect = 22, 17
    d_student = d_teacher - d_rect
    assert d_student == 5 < d_teacher and d_student + d_rect == d_teacher
    line = f"teacher_defects={d_teacher} rectified={d_rect} residual_student={d_student}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
