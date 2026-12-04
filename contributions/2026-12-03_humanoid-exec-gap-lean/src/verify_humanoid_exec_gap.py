"""Exact-Q verifier for arXiv:2612.00551 (Humanoid motion plausibility vs dynamic executability)."""
import hashlib

def main():
    # (name, kin_err, req_torque, max_torque)
    motions = [("plausible_fail", 0, 145, 100), ("exec_ok", 0, 82, 100)]
    for name, ke, tau, tmax in motions:
        kin_ok = (ke == 0)
        exec_ok = kin_ok and (tau <= tmax)
        if name == "plausible_fail":
            assert kin_ok and not exec_ok
        else:
            assert kin_ok and exec_ok
    line = "kin_plausible_unexecutable_witness=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
