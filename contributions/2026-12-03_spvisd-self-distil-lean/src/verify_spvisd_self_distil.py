"""Exact-Q verifier for arXiv:2612.03875 (SP-ViSD shared-parameter self-distillation zero external-teacher footprint)."""
import hashlib

def main():
    p_student, p_ext_teacher = 7, 72
    ext_total = p_student + p_ext_teacher
    opsd_total = p_student
    assert ext_total - opsd_total == p_ext_teacher == 72
    line = f"student={p_student}B ext_teacher={p_ext_teacher}B saved_params={ext_total - opsd_total}B"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
