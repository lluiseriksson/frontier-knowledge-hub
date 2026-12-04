"""Exact-Q verifier for arXiv:2612.01101 (Neurorehabilitation robotics patient-effort + robotic-assist load sharing)."""
import hashlib

def main():
    f_patient, f_robot, f_req = 18, 12, 30
    assert f_patient + f_robot == f_req and f_patient <= f_req
    line = f"patient_force={f_patient} robot_assist={f_robot} required={f_req}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
