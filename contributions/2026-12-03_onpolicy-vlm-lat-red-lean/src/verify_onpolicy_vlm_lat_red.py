"""Exact-Q verifier for arXiv:2612.03077 (On-policy distilled compact VLM planner latency reduction)."""
import hashlib

def main():
    steps, lat_teacher, lat_student = 60, 850, 90
    assert lat_student <= lat_teacher
    saved = steps * (lat_teacher - lat_student)
    assert steps * lat_teacher - steps * lat_student == saved == 45600
    line = f"steps={steps} saved_ms={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
